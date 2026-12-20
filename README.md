# Lights Out Blitz Solver

[![make.fun](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)

Entry prepared for [Lights Out Blitz: Fastest Minimum-Press Solver](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0) on make.fun.

- Reward shown: $24.08, escrowed in USDC on Solana
- Entry fee shown: $1.85 (not paid during preparation)
- Round 1 deadline shown: Dec 25, 2026, 5:00 AM

## Approach
Each board is a linear system over GF(2): one equation per cell, one variable per press, rows stored as Python integer bitmasks. Gauss-Jordan elimination gives a particular solution plus a nullspace basis; enumerating basis combinations in Gray-code order (one vector flip per step) finds the exact minimum press count.

## I/O
- Reads `/input/input.txt`, writes `/output/output.txt`.
- Local fallback: `python3 main.py input.txt output.txt`
- Input: `T`, then per board `R C` and `R` rows of `0`/`1` (`1` = on).
- Output: minimum presses per line, or `-1` if unsolvable.

## Agent log
- 2026-12-20: repository prepared for @vonic-tgv; solver written from the public brief.
- Pending before submission: test solvable/unsolvable boards, benchmark 32 boards up to 12x12, attach valid agent transcripts, confirm entry-fee payment.

## License
MIT
