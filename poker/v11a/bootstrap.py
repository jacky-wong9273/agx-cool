"""Path setup for poker v11a (Plan A hybrid).

The engine (`poker.py`), the H1-v7 teacher port (`h1v7.py`), the escalators,
and `reward_xform.spr_of` are imported from `poker/v10` and pinned by sha256
in `test_rules.py`. They are not copied, so a fix there cannot silently miss
this folder.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V10 = os.path.normpath(os.path.join(HERE, "..", "v10"))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
for p in (V10, HERE):
    if p not in sys.path:
        sys.path.insert(0, p)
