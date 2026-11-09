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


def _put_front(path):
    """Move `path` to sys.path[0].

    Running a script in this folder already puts the script directory on
    sys.path, so "insert if absent" left poker/v10 in front. A spawned
    child copies that list and imports bootstrap again. poker/v10/bootstrap.py
    is a different module and has no HERE, which is the Windows
    ProcessPool failure in w2_ablate.py (residual.WEIGHTS_DIR).
    """
    path = os.path.normpath(path)
    key = os.path.normcase(path)
    rest = []
    for entry in sys.path:
        try:
            same = os.path.normcase(os.path.normpath(entry)) == key
        except (TypeError, ValueError):
            same = False
        if not same:
            rest.append(entry)
    sys.path[:] = [path] + rest


_put_front(V10)
_put_front(HERE)
