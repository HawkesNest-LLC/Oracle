# RSI-001 execution receipt
Date: 2026-12-16 Central. Execution occurred in a disposable local workspace, no API invocations or additional paid spend. No repository production writes or deployment. The public review branch is delivery only.
Source commit: 50e6542d9eafff4f0881958d9bdb9ff152d326f9.
Recovered Git blobs: policy.py 5a68393118ec15081c42e1c959a26d89c41c7164; ledger.py 55d5591571331434529d5ff7b99b20da50cd5732; engine.py 63a553690d0073c61bb334ef26348510ea689005; prior benchmark 97a3241666f42e296c7325fe7897f51e6f88a1ca; prior results 2e7f00fb042c1aa0e99b47a73ef4bcb9e2fc4182.
Commands executed: node prior_benchmark.js (parsed equality PASS); python supervisor.py; python holdout.py 225700524408969; python independent_check.py; repeated all three with bytewise comparison PASS. Each run subject to shell CPU limit 45 seconds and timeout 60 seconds. Python 3.12.16, Node 24.24.0. Protected code and recovered policy/ledger copied locally, checksummed before and after all runs. Candidate limit 30 per arm, 10 generations, 400 dev and 600 holdout cases. No model calls. Five invalid configuration tests, three existing policy checks, ledger chain verification and mutation denial PASS.
Holdout seed generated using secrets.randbits(48) only after the frozen configuration file was produced and hashed. It is retired after this pilot; no sealed external answer key used.
All metrics recomputed independently by separate SQL check; no external investigator or Claude run claimed.

SHA-256 (local executed and derived files; recovered scripts were materialized as UTF-8 with terminating newline):

~~~
d98412e31b39533c8b0e2681aa8a89155f7961f8be75d991569cc50c0f0a3048  benchmark.py
fb518993182c818863f79632933752222b9e7dab70d830958526c04cd5f798eb  holdout.py
73a8d1ae1e584c84d36c96adb778464f1662b4ce2338f6ecc858d154114c96d2  independent_check.py
983aaf462dcfdd5fb0d9799140279df37aabd4cc1e1404381a9d856048faf36e  supervisor.py
879d4f1a4740406a77782a900359f73392a31ee80e3022524cd6a0bb058f7ccc  frozen.json
953c2db63f1eaf07bc4c7f19dd7da44ad13244e23c18e6f76bfbe81325c09f79  results.json
d7c6ae78ca52180ca353a0065a110d9d39acc74f6f6e6a02a6ec9c9fbd01db74  validation.json
8f57597d3dfc39ef4524ecfb66eb68f6961de53db4bae78a8f1528ef9b217a7a  paired_analysis.json
6b1cb9676efbce33c10affb2b593d712204bd04857ea28b4bcd68f6a90a59544  experiment_ledger.json
05c424af97e297b5f445c3045bbae930e58fc0e710cf7e903895a16e438bebbe  raw_predictions.json
ac6abf3e18d776255f54c16c53dfc5d28a0db809cb676e72cbe32196cdede120  recovered/policy.py
205b496be49425f97d306c9fefad52044659eb59e0017e1f49d2d6308cb5092a  recovered/ledger.py
~~~

Final standalone finalizer reproduced the earlier paired-analysis and isolated-ledger bytes exactly. Executed under the same resource caps. SHA-256: 5d4a2c713f307ea02be0f0398272bcc3d3f5025735f2ca68d48accc201623a88 (finalize.py).
