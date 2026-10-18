"""Put the continuous-v1 simulator on sys.path.

poker/v10 trains a new paradigm on the same rsi-poker-4.1 engine, features,
size map, and 120→256→256 trunk as poker/v9nn. Those modules stay in v9nn so
the legal rules cannot drift between the two trees.
"""
import sys
from pathlib import Path

V9 = Path(__file__).resolve().parent.parent / "v9nn"
_p = str(V9)
if _p not in sys.path:
    sys.path.insert(0, _p)
