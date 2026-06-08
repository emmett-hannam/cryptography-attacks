# Cryptography Attacks

Two cryptanalysis projects from UVA's **Cryptography** course (Spring 2024) — each *breaks* a
deliberately weak cryptographic primitive rather than implementing one. Both are self-contained Python.

> 🗓️ Built Feb–Apr 2024 · 🐍 Python 3
>
> 📦 *Archival import (2026). Commit dates backdated to the original work. The "oracle" classes
> (`uva_random.py`, `uva_rsa.py`) are the course-provided vulnerable targets; the `*_soln.py` files are my
> attacks. All keys/seeds here are course test vectors — no real secrets.*

## `prng-attack/` — predicting a weak PRNG

The target (`uva_random.py`) is a Mersenne-Twister-style generator with a weak output transform and
poor seeding. The attack (`proj1_soln.py`) has two parts:

1. **Seed recovery** — given a single output and the day it was generated, brute-force the seed within the
   86,400-second window around midnight (the generator was seeded from a Unix timestamp).
2. **Next-value prediction** — after observing 650+ outputs, invert the output function (multiply by the
   modular inverse of the multiplier) to recover internal states, replay the twist, and predict the next
   value exactly — without ever knowing the seed.

## `rsa-timing-attack/` — RSA key recovery via timing side-channel

The target (`uva_rsa.py`) exposes decryption oracles whose running time leaks information about the
private exponent during modular exponentiation. The attack (`proj2_soln.py`) recovers private-key bits by
measuring timing differences and performing an iterative binary search — escalating from the first few
bits to full 2048-bit private-key recovery. `proj2_report.pdf` is the writeup.

## Running

```bash
cd prng-attack && python3 proj1_soln.py     # runs the built-in sample checks
cd rsa-timing-attack && python3 proj2_soln.py
```

## Note

These are academic exercises demonstrating *why* weak randomness and naive (non-constant-time)
implementations are dangerous. The targets are intentionally vulnerable teaching code.
