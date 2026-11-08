"""A plain (mu/mu_w, lambda)-CMA-ES (Hansen, "The CMA Evolution Strategy: A Tutorial", 2016), minimizing.

No dependency beyond numpy. ``state()`` / ``from_state()`` round-trip through
JSON so a tuning run can resume from its last generation.
"""

from __future__ import annotations

import math

import numpy as np


class CMA:
    def __init__(self, x0, sigma0: float, popsize: int | None = None, seed: int = 0, sigma_max: float = 0.5):
        x0 = np.asarray(x0, dtype=float)
        n = x0.size
        self.n = n
        self.mean = x0.copy()
        self.sigma = float(sigma0)
        self.sigma_max = float(sigma_max)
        self.lam = int(popsize or 4 + int(3 * math.log(n)))
        self.mu = self.lam // 2
        w = np.log(self.mu + 0.5) - np.log(np.arange(1, self.mu + 1))
        self.w = w / w.sum()
        self.mueff = 1.0 / float(np.sum(self.w**2))
        self.cc = (4 + self.mueff / n) / (n + 4 + 2 * self.mueff / n)
        self.cs = (self.mueff + 2) / (n + self.mueff + 5)
        self.c1 = 2 / ((n + 1.3) ** 2 + self.mueff)
        self.cmu = min(1 - self.c1, 2 * (self.mueff - 2 + 1 / self.mueff) / ((n + 2) ** 2 + self.mueff))
        self.damps = 1 + 2 * max(0.0, math.sqrt((self.mueff - 1) / (n + 1)) - 1) + self.cs
        self.chi_n = math.sqrt(n) * (1 - 1 / (4 * n) + 1 / (21 * n * n))
        self.pc = np.zeros(n)
        self.ps = np.zeros(n)
        self.C = np.eye(n)
        self.gen = 0
        self.seed = int(seed)
        self._decompose()

    def _decompose(self) -> None:
        self.C = (self.C + self.C.T) / 2
        d2, b = np.linalg.eigh(self.C)
        self.D = np.sqrt(np.maximum(d2, 1e-20))
        self.B = b
        self.inv_sqrt_c = b @ np.diag(1 / self.D) @ b.T

    def ask(self) -> np.ndarray:
        rng = np.random.default_rng([self.seed, self.gen])
        z = rng.standard_normal((self.lam, self.n))
        return self.mean + self.sigma * (z * self.D) @ self.B.T

    def tell(self, xs: np.ndarray, fs) -> None:
        xs = np.asarray(xs, dtype=float)
        order = np.argsort(np.asarray(fs, dtype=float), kind="stable")
        sel = xs[order[: self.mu]]
        old = self.mean
        self.mean = self.w @ sel
        y = (self.mean - old) / self.sigma
        n = self.n
        self.ps = (1 - self.cs) * self.ps + math.sqrt(self.cs * (2 - self.cs) * self.mueff) * (self.inv_sqrt_c @ y)
        ps_norm = float(np.linalg.norm(self.ps))
        hsig = ps_norm / math.sqrt(1 - (1 - self.cs) ** (2 * (self.gen + 1))) / self.chi_n < 1.4 + 2 / (n + 1)
        self.pc = (1 - self.cc) * self.pc + hsig * math.sqrt(self.cc * (2 - self.cc) * self.mueff) * y
        art = (sel - old) / self.sigma
        self.C = (
            (1 - self.c1 - self.cmu) * self.C
            + self.c1 * (np.outer(self.pc, self.pc) + (1 - hsig) * self.cc * (2 - self.cc) * self.C)
            + self.cmu * (art.T * self.w) @ art
        )
        self.sigma = min(self.sigma_max, self.sigma * math.exp((self.cs / self.damps) * (ps_norm / self.chi_n - 1)))
        self.gen += 1
        self._decompose()

    def state(self) -> dict:
        return {
            "mean": self.mean.tolist(),
            "sigma": self.sigma,
            "sigma_max": self.sigma_max,
            "lam": self.lam,
            "seed": self.seed,
            "gen": self.gen,
            "pc": self.pc.tolist(),
            "ps": self.ps.tolist(),
            "C": self.C.tolist(),
        }

    @classmethod
    def from_state(cls, s: dict) -> "CMA":
        es = cls(np.array(s["mean"]), s["sigma"], s["lam"], s["seed"], s.get("sigma_max", 0.5))
        es.gen = int(s["gen"])
        es.pc = np.array(s["pc"])
        es.ps = np.array(s["ps"])
        es.C = np.array(s["C"])
        es._decompose()
        return es
