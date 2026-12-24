"""
File Name                       : FlagEnc.py
Directory                       : .
File Size                       : 1056 bytes
File Modification Date/Time     : 2026:12:24 21:10:01+05:30
File Access Date/Time           : 2026:12:24 21:10:01+05:30
File Inode Change Date/Time     : 2026:12:24 21:10:01+05:30
File Permissions                : -rw-r--r--
File Type                       : TXT
File Type Extension             : txt
MIME Type                       : text/plain
MIME Encoding                   : us-ascii
Newlines                        : Unix LF
Line Count                      : 59
Word Count                      : 103

"""


import json
import time

from argon2.low_level import hash_secret_raw, Type
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# Configuration
PLAINTEXT = "<REDACTED>"
PASSWORD = "<REDACTED>"

# Argon2id parameters
SALT_SIZE = 16
KEY_SIZE = 32  # 256 bits
TIME_COST = 3
MEMORY_COST = 65536  # 64 MiB
PARALLELISM = 4

timestamp = int(time.time())

salt = timestamp.to_bytes(8, "big") * 2
nonce = timestamp.to_bytes(12, "big")

key = hash_secret_raw(
    secret=PASSWORD.encode("utf-8"),
    salt=salt,
    time_cost=TIME_COST,
    memory_cost=MEMORY_COST,
    parallelism=PARALLELISM,
    hash_len=KEY_SIZE,
    type=Type.ID
)

aesgcm = AESGCM(key)

ciphertext = aesgcm.encrypt(
    nonce,
    PLAINTEXT.encode("utf-8"),
    None
)

encrypted_data = {
    "algorithm": "AES-256-GCM",
    "kdf": "Argon2id",
    "salt": salt.hex(),
    "nonce": nonce.hex(),
    "ciphertext": ciphertext.hex(),
    "time_cost": TIME_COST,
    "memory_cost": MEMORY_COST,
    "parallelism": PARALLELISM
}

print(json.dumps(encrypted_data, indent=4))
