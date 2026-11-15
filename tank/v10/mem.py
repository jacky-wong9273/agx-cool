"""How much GPU memory a critic minibatch needs, and when the card is already taken.

The byte figures are a linear extrapolation of one CPU measurement of the shipped
critic (channels 32, blocks 4, hidden 128, map 21) at batch 32: live tensor bytes
during forward, backward and one Adam step, torch 2.15. They are only used to skip
a size, or to refuse to start. A size that runs reports a measured speed. A size
that does not run has no speed.

fp32 peak was 742,430 bytes per row. autocast (bfloat16 on that CPU) was 388,946.
A CUDA workspace is not in those figures, so callers keep ``HEADROOM_BYTES`` free
on top. On the 15.57 GiB 4080 (16,718,168,064 bytes) a 16,384-row fp32 step fits
and a 65,536-row step does not, with or without autocast.
"""

from __future__ import annotations

BYTES_PER_ROW_FP32 = 742_430
BYTES_PER_ROW_AMP = 388_946
HEADROOM_BYTES = 2 * 1024**3
REF_CHANNELS = 32
REF_BLOCKS = 4
REF_N = 21


def critic_bytes(batch: int, channels: int, blocks: int, n: int, amp: bool) -> int:
    """Estimated peak live bytes for one critic step. Does not include headroom."""
    spatial = max(int(channels), 1) * max(int(blocks), 1) * int(n) * int(n)
    ref = REF_CHANNELS * REF_BLOCKS * REF_N * REF_N
    per = (BYTES_PER_ROW_AMP if amp else BYTES_PER_ROW_FP32) * spatial / ref
    return int(batch * per)


def step_bytes(batch: int, channels: int, blocks: int, n: int, amp: bool) -> int:
    """Estimated peak plus the headroom a size must leave free."""
    return critic_bytes(batch, channels, blocks, n, amp) + HEADROOM_BYTES


def fits(free_bytes: int, batch: int, channels: int, blocks: int, n: int, amp: bool) -> bool:
    return int(free_bytes) >= step_bytes(batch, channels, blocks, n, amp)


def skip_row(free_bytes: int, total_bytes: int, batch: int, channels: int, blocks: int, n: int, amp: bool) -> dict | None:
    """The bench row for a size that is not attempted. None when the size fits.

    The row has no ``samples_per_s``. A speed is written only by a size that ran.
    """
    if fits(free_bytes, batch, channels, blocks, n, amp):
        return None
    need = step_bytes(batch, channels, blocks, n, amp)
    return {
        "minibatch": int(batch), "amp": bool(amp), "ran": False,
        "why": f"skipped: estimated {need} bytes with headroom, {int(free_bytes)} bytes free of {int(total_bytes)}",
        "estimated_bytes": need, "free_bytes": int(free_bytes),
    }


def oom_row(batch: int, amp: bool, message: str) -> dict:
    """The bench row for a size that was attempted and ran out of memory. No speed."""
    lines = str(message).splitlines()
    return {"minibatch": int(batch), "amp": bool(amp), "ran": False, "why": (lines[0] if lines else "")[:300]}


def parse_compute_apps(text: str) -> list[dict]:
    """Rows from ``nvidia-smi --query-compute-apps=pid,process_name,used_gpu_memory --format=csv,noheader,nounits``.

    Memory in that report is MiB. Unparseable lines are ignored.
    """
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.lower().startswith("pid"):
            continue
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 3:
            continue
        try:
            pid = int(parts[0])
            mebibytes = float(parts[-1])
        except ValueError:
            continue
        rows.append({"pid": pid, "name": ",".join(parts[1:-1]).strip(), "bytes": int(mebibytes * 1024 * 1024)})
    return rows


def busy_message(total_bytes: int, free_bytes: int, apps: list[dict], our_pids: set[int], smi_text: str) -> str | None:
    """A message when some other process already holds most of the card, else None.

    "Most" is half of ``total_bytes``. Memory attributed to ``our_pids`` is ours.
    When the free memory is under half and the compute-app list does not account for
    it, the message still says so and includes the nvidia-smi text.
    """
    if total_bytes <= 0:
        return None
    others = [a for a in apps if a.get("pid") not in our_pids]
    other_bytes = sum(int(a.get("bytes") or 0) for a in others)
    our_bytes = sum(int(a.get("bytes") or 0) for a in apps if a.get("pid") in our_pids)
    unnamed = 0
    if total_bytes and free_bytes * 2 < total_bytes and our_bytes * 2 < total_bytes and other_bytes * 2 < total_bytes:
        unnamed = max(0, int(total_bytes) - int(free_bytes) - our_bytes)
    if other_bytes * 2 < total_bytes and unnamed <= 0:
        return None
    lines = [
        "this GPU is not free enough to bench or train.",
        f"total_bytes={int(total_bytes)} free_bytes={int(free_bytes)}",
        "other processes:",
    ]
    for a in others:
        lines.append(f"  pid={a.get('pid')} name={a.get('name')} bytes={a.get('bytes')}")
    if unnamed > 0:
        lines.append(f"  pid=? name=not listed by nvidia-smi bytes={unnamed}")
    if smi_text:
        lines.append(smi_text.rstrip())
    return "\n".join(lines)
