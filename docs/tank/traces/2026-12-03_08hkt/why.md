# Why this directory is the train set

The fine-tune train set is our live official MAIN version-13 matches from 2026-12-02T08:00:00+08:00 through 2026-12-03T08:00:00+08:00 (inclusive start, exclusive end, Asia/Hong_Kong). Version 13 is code hash `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`.

The version changed inside the window: the last v12 job is `2026-12-02T17:40:06.415568+08:00`, and the first v13 job is `2026-12-02T17:45:06.300210+08:00`.

v12 is hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`: 117 matches and 55609 decision rows. Those job and training files are under `excluded/v12/` and included_in_corpus is false. They are inventoried, not the train set.

The 171 v13 matches, 83145 decision rows (place 1: 37, place 2: 48, place 3: 45, place 4: 41), are the train set. Other official MAIN matches from this window stay in excluded/.

