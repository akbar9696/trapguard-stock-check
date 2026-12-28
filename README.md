# TrapGuard Stock Check

Retail buyers of tokenized stocks can't tell a real Coinbase-issued token
from a lookalike, or notice when the DEX price sits far above official NAV.
TrapGuard turns keldrin's free verification API into one plain verdict:
**TRAP / CAUTION / CLEAN**, with the failing checks listed as evidence.

## Run
```bash
python3 trapguard.py NVDAc AAPLc TSLAc
```
No API key, no token purchase. Uses `x-keldrin-client: trapguard-stock-check`.
Not investment advice — proof display only.

Built for Build with keldrin, Builder Campaign 01.
