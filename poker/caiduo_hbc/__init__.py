"""Hierarchical behavior cloning for 財多身子弱.

The job list and the bars are docs/poker/traces/2026-11-14_caiduo_hbc_line.json
(paradigm_id caiduo-hbc-line-v1). This package trains caiduo-hbc-line-v3:
the same net, with a big-blind offset size head whose loss does not enter
the trunk. It does not edit poker/runscript.js and it does not post a tip.
"""

from poker.caiduo_hbc.sealed import PARADIGM_ID

__all__ = ["PARADIGM_ID"]
