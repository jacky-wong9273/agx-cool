"""Resume restores the CPU RNG after map_location has moved it.

``torch.get_rng_state`` is a CPU byte tensor. ``Trainer.load`` keeps
``map_location=self.device`` so the actor, the critic and the optimizer stay
on the training device. On CUDA that map puts the RNG tensor on the GPU, and
``torch.set_rng_state`` raises ``TypeError: RNG state must be a torch.ByteTensor``.
These tests call that one-liner on a tensor it refuses, then restore through
``cpu_byte_rng``. No farm checkpoint is read.
"""

import os
import tempfile
import unittest
from unittest import mock

import torch

from tank.v10.spec import HERE
from tank.v10.train import Trainer, cpu_byte_rng, load_config


def _tensors(value):
    if torch.is_tensor(value):
        yield value
        return
    if isinstance(value, dict):
        for item in value.values():
            yield from _tensors(item)


def _saved_rng() -> torch.Tensor:
    torch.manual_seed(12345)
    torch.rand(8)
    return torch.get_rng_state().clone()


def _refused(state: torch.Tensor) -> list[tuple[str, torch.Tensor]]:
    """Tensors of the same bytes that ``set_rng_state`` refuses.

    A strided CPU ``uint8`` tensor is a ``torch.ByteTensor`` on this build
    (``isinstance`` is true, ``type`` is ``torch.Tensor``), so it cannot stand
    in for the refusal. The CPU stand-in is an ``int8`` view of those bytes:
    the same ``TypeError``, and ``.to(dtype=torch.uint8)`` keeps the bits.
    With CUDA, the mapped tensor is the ``uint8`` tensor ``map_location``
    would put on the device.
    """
    cases = [("cpu-int8", state.detach().view(torch.int8).contiguous())]
    if torch.cuda.is_available():
        cases.append(("cuda-uint8", state.detach().to(device="cuda")))
    return cases


class RngResume(unittest.TestCase):
    def setUp(self):
        self.saved = torch.get_rng_state().clone()
        self.threads = torch.get_num_threads()

    def tearDown(self):
        torch.set_rng_state(self.saved)
        torch.set_num_threads(self.threads)

    def _restores(self, bad: torch.Tensor, state: torch.Tensor) -> torch.Tensor:
        untouched = (bad.detach().cpu().clone(), bad.dtype, bad.device.type)
        out = cpu_byte_rng(bad)
        self.assertIsInstance(out, torch.ByteTensor)
        self.assertEqual(out.dtype, torch.uint8)
        self.assertEqual(out.device.type, "cpu")
        self.assertTrue(out.is_contiguous())
        self.assertTrue(torch.equal(out, state))
        self.assertEqual(bad.dtype, untouched[1])
        self.assertEqual(bad.device.type, untouched[2])
        self.assertTrue(torch.equal(bad.detach().cpu(), untouched[0]))
        torch.set_rng_state(out)
        drawn = torch.rand(4).clone()
        torch.set_rng_state(state)
        self.assertTrue(torch.equal(drawn, torch.rand(4)))
        return out

    def test_the_one_liner_rejects_a_mapped_tensor_and_the_fix_restores_it(self):
        state = _saved_rng()
        for name, bad in _refused(state):
            self.assertNotIsInstance(bad, torch.ByteTensor, name)
            with self.assertRaises(TypeError) as caught:
                torch.set_rng_state(bad)
            self.assertEqual(str(caught.exception), "RNG state must be a torch.ByteTensor", name)
            self._restores(bad, state)

        if not torch.cuda.is_available():
            return
        # The load path: map_location moves the saved CPU RNG and the weights together.
        fd, path = tempfile.mkstemp(suffix=".pt")
        os.close(fd)
        try:
            weight = torch.randn(2, 3)
            torch.save({"torch_rng": state, "weight": weight}, path)
            ck = torch.load(path, map_location=torch.device("cuda"), weights_only=False)
            self.assertEqual(ck["torch_rng"].device.type, "cuda")
            self.assertEqual(ck["torch_rng"].dtype, torch.uint8)
            self.assertEqual(ck["weight"].device.type, "cuda")
            with self.assertRaises(TypeError) as caught:
                torch.set_rng_state(ck["torch_rng"])
            self.assertEqual(str(caught.exception), "RNG state must be a torch.ByteTensor")
            self._restores(ck["torch_rng"], state)
            self.assertEqual(ck["weight"].device.type, "cuda")
        finally:
            os.remove(path)

    def test_a_plain_cpu_uint8_tensor_and_the_saved_state_round_trip(self):
        state = _saved_rng()
        plain = torch.tensor(state.numpy().copy(), dtype=torch.uint8)
        self.assertIs(type(plain), torch.Tensor)
        self.assertIs(type(state), torch.Tensor)
        self.assertEqual(plain.dtype, torch.uint8)
        self.assertEqual(plain.device.type, "cpu")
        # On this build the one-liner already accepts a strided CPU uint8 tensor.
        torch.set_rng_state(plain)
        self.assertTrue(torch.equal(torch.get_rng_state(), state))
        self._restores(plain, state)
        self._restores(state, state)

        base = torch.empty(state.numel() * 2, dtype=torch.uint8)
        base[::2].copy_(state)
        skipped = base[::2]
        self.assertFalse(skipped.is_contiguous())
        self.assertIsInstance(skipped, torch.ByteTensor)
        with self.assertRaises(RuntimeError) as caught:
            torch.set_rng_state(skipped)
        self.assertIn("contiguous", str(caught.exception))
        self._restores(skipped, state)

        def not_a_byte_tensor(obj, cls):
            if cls is torch.ByteTensor:
                return False
            return isinstance(obj, cls)

        with mock.patch("tank.v10.train.isinstance", side_effect=not_a_byte_tensor, create=True):
            rebuilt = cpu_byte_rng(plain)
        self.assertIsInstance(rebuilt, torch.ByteTensor)
        self.assertTrue(torch.equal(rebuilt, state))
        torch.set_rng_state(rebuilt)
        self.assertTrue(torch.equal(torch.get_rng_state(), state))

        with self.assertRaises(TypeError) as caught:
            cpu_byte_rng([0])
        self.assertIn("torch_rng", str(caught.exception))

    def test_load_keeps_the_training_device_and_restores_a_refused_rng(self):
        state = _saved_rng()
        cfg = load_config(os.path.join(HERE, "config.smoke.json"))
        tmp = tempfile.TemporaryDirectory()
        device = torch.device("cpu")
        first = None
        resumed = None
        seen = []
        try:
            first = Trainer(cfg, tmp.name, device, workers=0)
            torch.set_rng_state(state)
            first.save()
            self.assertEqual(next(first.actor.parameters()).device, device)
            first.close()
            first = None

            path = os.path.join(tmp.name, "ckpt.pt")
            ck = torch.load(path, map_location=device, weights_only=False)
            self.assertIsInstance(ck["torch_rng"], torch.ByteTensor)
            self.assertTrue(torch.equal(ck["torch_rng"], state))
            ck["torch_rng"] = state.view(torch.int8).contiguous().clone()
            torch.save(ck, path)

            loaded = torch.load(path, map_location=device, weights_only=False)
            self.assertEqual(loaded["torch_rng"].dtype, torch.int8)
            for key in ("actor", "critic", "opt_a", "opt_c"):
                for tensor in _tensors(loaded[key]):
                    self.assertEqual(tensor.device.type, device.type, key)
            with self.assertRaises(TypeError) as caught:
                torch.set_rng_state(loaded["torch_rng"])
            self.assertEqual(str(caught.exception), "RNG state must be a torch.ByteTensor")
            before = torch.load(path, map_location="cpu", weights_only=False)["torch_rng"].clone()

            real_load = torch.load

            def spy(file, *args, **kwargs):
                if str(file).endswith("ckpt.pt"):
                    seen.append(kwargs.get("map_location"))
                return real_load(file, *args, **kwargs)

            with mock.patch("torch.load", spy):
                resumed = Trainer(cfg, tmp.name, device, workers=0, resume=True)
            self.assertEqual(seen, [device])
            self.assertIsInstance(seen[0], torch.device)
            self.assertTrue(torch.equal(torch.get_rng_state(), state))
            self.assertEqual(next(resumed.actor.parameters()).device, device)
            self.assertEqual(next(resumed.critic.parameters()).device, device)
            on_disk = torch.load(path, map_location="cpu", weights_only=False)["torch_rng"]
            self.assertEqual(on_disk.dtype, torch.int8)
            self.assertTrue(torch.equal(on_disk, before))
        finally:
            if first is not None:
                first.close()
            if resumed is not None:
                resumed.close()
            tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
