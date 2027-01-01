---
layout: default
title: "Hash Puzzles 4"
type: writeup 
categories: [crypto]
permalink: /writeups/:categories/:title/
date: 2027-01-01
description: "Hash Bruteforce"
event: "idkCTF 2026"
---

__Challenge Name__: Hash Puzzles 4

__Challenge Description__:
```
Two was easy. How about three?

Find three distinct ASCII strings whose SHA-256 hashes share the exact same **first 7 hexadecimal characters** (28 bits).

Each string must have a specific prefix:

- `red_<nonce>`
- `blue_<nonce>`
- `green_<nonce>`

Each `<nonce>` must be a decimal integer between `0` and `9999999`, inclusive, without leading zeroes.

### Submission format

`red_<nonce1>|blue_<nonce2>|green_<nonce3>`

### Rules

- All three SHA-256 digests must have identical first 7 hexadecimal characters.
- Hash each individual string separately.
- Do not include the `|` separator when hashing.
- The complete SHA-256 digests do not need to match.
- No leading zeroes in any nonce.

**Example submission:**

`red_123|blue_456|green_789`

This is not a valid collision.

Three messages. One fingerprint. Good luck.
```
__Challenge Category__: Hash Puzzles

__Points__: 400

__Solves__: 137

__Solution Development__:
The challenge is nothing but a simple bruteforce to find a hash which gives the first 7 hex characters to be the same, running the bruteforce in a os thread pool in chunks to speed up the process using the following script,
```
import hashlib
import os
from concurrent.futures import ProcessPoolExecutor

COLOURS = ("red", "blue", "green")
PREFIX_LEN = 7
LIMIT = 10_000_000      # nonces 0..9999999
CHUNK = 50_000          # nonces per task


def digest(text):
    return hashlib.sha256(text.encode("ascii")).hexdigest()


def hash_chunk(task):
    colour, start = task
    end = min(start + CHUNK, LIMIT)
    return colour, [(digest(f"{colour}_{n}")[:PREFIX_LEN], n) for n in range(start, end)]


def main():
    seen = {c: {} for c in COLOURS}     # colour -> {prefix: nonce}
    workers = os.cpu_count() or 4

    with ProcessPoolExecutor(max_workers=workers) as pool:
        for start in range(0, LIMIT, CHUNK * workers):
            tasks = [(c, s)
                     for s in range(start, min(start + CHUNK * workers, LIMIT), CHUNK)
                     for c in COLOURS]

            for colour, results in pool.map(hash_chunk, tasks):
                others = [seen[c] for c in COLOURS if c != colour]
                for prefix, nonce in results:
                    seen[colour].setdefault(prefix, nonce)
                    if all(prefix in o for o in others):
                        answer = [f"{c}_{seen[c][prefix]}" for c in COLOURS]
                        for s in answer:
                            print(f"{s:<16} {digest(s)}")
                        print("\nSubmit:", "|".join(answer))
                        return

            print(f"searched {len(seen['red']):,} unique prefixes per colour...", flush=True)

    print("No match found")


if __name__ == "__main__":
    main()
```
Running this gave the solution `red_147061|blue_280671|green_108489`!
