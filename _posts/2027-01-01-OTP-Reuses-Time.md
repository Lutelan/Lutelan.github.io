---
layout: default
title: "OTP Reuses Time"
type: writeup 
categories: [crypto]
permalink: /writeups/:categories/:title/
date: 2026-01-01
description: "Weak Encryption"
event: "idkCTF 2026"
---

__Challenge Name__: OTP Reuses Time

__Challenge Description__: 
```
A chat relay trusted local time for one-time pad generation. The logs disagree with the clock just enough to matter.
```
__Challenge Category__: Crypto

__Points__: 300

__Solves__: 61

#### Solution Development
The challenge gives us the following `access.log`
```
2026-04-12T07:33:17.111Z relay[4112]: worker online pid=4112 boot_probe=steady
2026-04-12T07:33:17.400Z relay[4112]: perf counter sync boot_delta_ms=+137 source=tsc
2026-04-12T07:33:19.877Z relay[4112]: POST /api/chat/0 status=202 mono_ms=1842 bytes=54
2026-04-12T07:33:20.459Z relay[4112]: POST /api/chat/1 status=202 mono_ms=2417 bytes=54
2026-04-12T07:33:21.069Z relay[4112]: POST /api/chat/2 status=202 mono_ms=3019 bytes=58
2026-04-12T07:33:21.990Z relay[4112]: POST /api/chat/3 status=202 mono_ms=3928 bytes=60
2026-04-12T07:33:22.773Z relay[4112]: POST /api/chat/4 status=202 mono_ms=4701 bytes=65
```
The cipher texts in `messages.enc` are as follows
```
00:035d6cb6861165d45a0f51b19e56b6cb3138ec85a525698234699b5ec041ea1c796ab2f02880be324da74f6ed603f556436227513f5a
01:ea334d8b89752a7e65408d687a1d239dbd798c97a802f2ec0c6f9cccf6419c3b010cb40c664b4618617292ee1d5331514bc9b9c21672
02:7da18a2c3c03b23f8fca86505fc5fc9e30df894db60c5dd94600c31decefe342f947c7bb91814d0a4d1539e5ef734e9a6c2d3bc0b4bd6590c381
03:46ea53c0952f46cfee7e63582d257319e6fe87dca332dd089baacacbabd20809d8cc1687adeb94e9e4a44eb39f71556160aadd81e0058b2710d9de58
04:cfaffb0486d5540b20b6f5a2d2ac343624c6779a3ece2de3295e3ac91fb2de2427b907c207fe85e1643c4229b060abe554945f9a73365b959278c535de9e4e644f
```

One can observe that the number of bytes match up from the POST requests to `/api/chat/*` and in the encrypted messages file, as seen from the challenge the one time pad seems to be derived from the time somehow, a valid guess would be time of startup, there is also a `ntp_drift.csv` which shows the time of the program drifting off by some milliseconds, however if it is only that much bruteforcing a valid enough range should give the answer instead of analysing the drifts to get the exact time. 

Lets take the start time as `2026-04-12T07:33:17.400Z` which is `1775979197400` in Unix time, adding the boot_delta_ms, we get `1775979197535`.  Using the following python code to run a 10 minute sweep ahead and behind this using the seed generation to be from random.Random in python
```
import random
from concurrent.futures import ThreadPoolExecutor

CHUNK_SIZE = 2000

encrypted_lines = []
with open("messages.enc", "r", encoding="utf-8") as source:
    for line in source:
        if line.strip():
            encrypted_lines.append(bytes.fromhex(line.split(":", 1)[1].strip()))


def decrypt_chunk(bounds):
    start, stop = bounds
    results = []
    for seed in range(start, stop):
        rng = random.Random(seed)
        decrypted_lines = []
        for data in encrypted_lines:
            decrypted_lines.append(
                bytes(b ^ rng.randint(0, 255) for b in data).decode("utf-8", errors="replace")
            )
        results.append((seed, decrypted_lines))
    return results


first_seed = 1775979197535 - (10 * 60 * 1000)
last_seed = 1775979197535 + (10 * 60 * 1000)
chunks = [
    (start, min(start + CHUNK_SIZE, last_seed + 1))
    for start in range(first_seed, last_seed + 1, CHUNK_SIZE)
]

with open("decrypted_sweep.txt", "w", encoding="utf-8") as output:
    with ThreadPoolExecutor() as pool:
        for results in pool.map(decrypt_chunk, chunks):
            for seed, lines in results:
                output.write(f"seed {seed}\n")
                output.write("\n".join(lines))
                output.write("\n\n\n")

print("Done.")
```
Finally running strings on the file and then a grep for `idk` we get,
```
amnesiac@Amnesiac:~/idk_ctf_solved/OTP-Reuses-Time$ strings decrypted_sweep.txt | grep idk
Didk
Sidk~
Pidkwq5
!idkZ
idk5 Wq
msg[04]|from=flagbot|body=idk{tim3_b4s3d_crypto_w4s_n3v3r_r4nd0m}
lidk
?idk
ridk
idk!
\idk P
5pKidk
Kp=sidk
```
And thus we have the flag!, `idk{tim3_b4s3d_crypto_w4s_n3v3r_r4nd0m}`.
