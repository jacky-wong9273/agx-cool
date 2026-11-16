"""`python -m poker.caiduo_hbc <fetch|g0|fit>`.

Train-epoch and score stay separate modules so the fit can spawn them with
only that split's manifest.
"""

from __future__ import annotations

import sys

from poker.caiduo_hbc import fetch, fit, g0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help"):
        print("usage: python -m poker.caiduo_hbc {fetch,g0,fit} ...", file=sys.stderr)
        return 0 if args else 2
    command, rest = args[0], args[1:]
    if command == "fetch":
        return fetch.main(rest)
    if command == "g0":
        return g0.main(rest)
    if command == "fit":
        return fit.main(rest)
    print(f"unknown command {command}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
