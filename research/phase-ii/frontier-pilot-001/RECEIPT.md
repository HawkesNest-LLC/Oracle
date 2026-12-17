# Execution receipt | OF-FRONTIER-PILOT-001
Source baseline: 50e6542d9eafff4f0881958d9bdb9ff152d326f9
Recovered paths: research/phase-ii/OF-EXP-002/{benchmark.js,results.json}; research/phase-ii/verification-001/{replicate.js,results.json}
Commands: node benchmark.js; node replicate.js; parsed JSON equality both PASS; python test_gateway.py PASS; python consolidation_pilot.py twice, cmp PASS.
Python: Python 3.12.16; Node: v24.24.0; MCP: 1.29.0
SHA-256 of local executed files (retrieved scripts materialized with terminating newline):
~~~
c49aea88ef9981f4519ab2b0e1c99af130cb3a783d0b0c0fb02e4c729a342e62  recovered/benchmark.js
52e8d245d4d5ba0f9143519cbcbb8174ee652d1443b3d09acfbd7305096da476  recovered/replicate.js
d1910e921491687c23dfabb0e022ffa699776b80cfecc432ca62de3efaee0b6e  recovered/memory-rerun.json
f3e08b6bc738c0a476de0dbd3b5d019ecfcdc44cfb561b20fd4613390a59ca2c  recovered/witness-rerun.json
062d718508301eedb1479211a49b9ae1eef38014fe78ce27ead286df24d3fd55  consolidation_pilot.py
d55753080dc1100c325f01f4859b8ba23f1b7b2afff3724fa17736f533808eb2  consolidation_results.json
5f9086e18e356904309ab3509a2f8fafada9f1df685dacfeca3aedfa29fd6960  gateway.py
2772753642337ad265226fbef1934d7e68faa3f5cbe54c4f9bc8152d6feb1727  test_gateway.py
1e776a0ca9b172043649a5542edb74fff6ee8ac8f4fd301843a135725b67c481  public_snapshot.json
~~~
No paid API invocations, production activation or model transfers executed. This is local execution plus reviewed public branch delivery, not third-party attestation.
