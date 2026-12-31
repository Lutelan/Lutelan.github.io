---
layout: default
title: "Hash Puzzles 12(idkCTF)"
type: writeup 
categories: [crypto]
permalink: /writeups/:categories/:title/
date: 2026-12-28
description: "Wagner's Algorithm"
event: "idkCTF 2026"
---
<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true
  }
};
</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

__Challenge Name__: Hash Puzzles 12

__Challenge Description__: 
```
Thirty-two inputs. One target. You've spent the entire series making hashes collide, converge, and cancel.
Now the operation has changed. There is no XOR this time.
You're working in the additive group of integers modulo (2^{120}).
Find 32 distinct nonces, one from each independent hash domain, whose hash values add up to the exact target.

### Hash function
There are 32 independent lanes, numbered `0` through `31`.
For lane `i` and nonce `n`, define:

H(i, n) = SHA256(
    b"HP12|lane|" +
    bytes([i]) +
    BE32(n)
)[:15]

Where:

- `bytes([i])` is the single raw byte containing the lane number.
- `BE32(n)` is the nonce encoded as exactly four unsigned big-endian bytes.
- `SHA256` is the standard SHA-256 hash function.
- `[:15]` means the first 15 raw digest bytes.

Interpret the 15-byte digest prefix as an unsigned **120-bit big-endian integer**.

### Objective

Find exactly 32 integers:
n0, n1, ..., n31

Such that:
[ \left(\sum_{i=0}^{31} H(i,n_i)\right)\bmod 2^{120}=T ]

The target `T`, expressed as exactly 30 lowercase hexadecimal characters, is:
`0e7b7e0b4cf7a8308a1dd067f00c7f`

### Restrictions

Each nonce must satisfy:
`0 <= n < 2097152`

All 32 nonces must be pairwise distinct. Every nonce must be assigned to its corresponding lane. You cannot reorder lanes or reuse values.
The hash results are treated as integers.The operation is ordinary integer addition modulo `2^120`, **not bitwise XOR**.
Every bit of the 120-bit result must match the target.

### Submission format

Submit exactly 32 comma-separated nonces. Each nonce must be written as exactly six lowercase hexadecimal characters.
The first value belongs to lane 0, the second to lane 1, continuing through lane 31.

For example:
000001,000002,000003,...

This is only an incomplete format example, not a solution.

Your submission must contain:

- Exactly 32 hexadecimal values.
- Exactly six lowercase hexadecimal characters per value.
- Exactly 31 commas.
- No duplicate nonces.
- No spaces, newlines, `0x` prefixes, or additional text.

### Objective

Find any valid 32-element solution.Your program must account for carries between bit positions while solving the modular sum equation.

The full SHA-256 digest is not being attacked. This challenge uses a deliberately truncated 120-bit output.

Thirty-two hashes. One hundred and twenty bits. Make the numbers add up.
```
__Challenge Category__: hash puzzles

__Points__: 1000

__Solves__: 103

### Solution Development
Well for one, the authors of this challenge are definitely averse to writing concise and short descriptions, but for once in a while this might be a challenge which actually warrants it. Before moving on too the solution let me explain what the problem want's us to find.

The challenge defines the following function(python syntax)
```
H(i, n) = SHA256(b"HP12|lane|" + bytes([i]) + BE32(n))(:15)
```
$i$ is a number which ranges for $0$ to $31$ both included, $n$ is a nonce which we choose that lies between $0$ and $2097152$. `bytes([i])` is the raw byte representation of $i$ itself and $BE32(n)$ is the nonce encoded as 4 unsigned big endian bytes.

The objective of the challenge is to find 32 nonces(one for each $i$ from 0 to 31), such that the following condition holds true,

$$\Bigr(\sum_{i = 0}^{31} H(i, n_i)\Bigl) \bmod 2^{120} = T$$

Where $T$ is `0e7b7e0b4cf7a8308a1dd067f00c7f`. That's it, and we need to submit these 32 nonces in order from $i = 0$ to $i = 31$ as comma separated values. This might seem like a insanely abstract problem, but it is not. It is related to the famous birthday collision problem. You might know that the probability of 2 peoples birthday being the same in a room of 23 people is about 1 in 2, this is a birthday collision problem. 

A general k-list version of this problem of this exists whose solution was given by David Wagner in his research paper __A Generalised Birthday Problem__. 
The general problem stated in his research paper is as follows. Given $k$ lists $L_1, L_2, \cdots, L_k$ of elements drawn uniformly and independently at random from $\\{0,1\\}^n$, find $x_1 \in L_1, x_2 \in L_2, \cdots, x_k \in L_k$ such that

$$x_1 \oplus x_2 \oplus \cdots \oplus x_k = 0$$

Now one might think how the hell is this related to the CTF challenge, but in reality it is exactly what the challenge is. Right now lets assume the CTF challenge is the above challenge and we will look see how the paper solves the above problem, a simple change will then allow us to slow the problem the actual challenge gives us.

Assume instead of $k$ sets for a moment we have 4, to find a solution such that $x_1 \oplus x_2 \oplus x_3 \oplus x_4 = 0$. We do the following, first we find elements in $L_1$ and $L_2$ such that their least significant $l$ bits are the same. How is $l$ determined, ill explain it later, now we have a list $L_{12}$ which is the product(result not multiplication) of all such pairs $x_{i} \oplus x_{j}$ where $x_i$ is from $L_1$ and $x_j$ is from $L_2$. Now ever single element in $L_{12}$ has its lower $l$ bits equal to zero, we do the same thing and obtain a set $L_{34}$.

Now we just find elements in both $L_{12}$ and $L_{34}$ who have all bits to be the same, xorring them together will give zero. Doing this we have the answer to our problem. The two elements we found from $L_{12}$ and $L_{34}$ which have all bits to be same where made from the elements of the four sets themselves, we just found 4 elements, one from each set whose xor is zero. 

For more than 4 sets of elements we just generalise this using a binary tree, the bottom layer is the pair of sets, the first layer above it is those whose lower $l_{h}$ bits match up, $h$ is the height in the, the expression for $l_h$ in the research paper is $l_h = hn/(1+lg\hspace{2mm}k)$. The next layer is those whose next $l_h$ bits match up and so till the final 2 where we match all the bits using a final operation. To find the original root elements, every single element of every single "match up" set carries pointers back to the two elements which made it so we can go back down the binary tree and find the original elements. (We may/may not find multiple solutions, we usually do.)

> For a more in depth and rigorous understanding of the algorithm look at the [research paper](https://www.enseignement.polytechnique.fr/informatique/profs/Francois.Morain/Master1/Crypto/projects/Wagner02.pdf)!

Now back to the original problem, how do we use this for our problem in which instead of a xor operation we have the sum modulo $2^{120}$?. Simple, instead of finding bits which match up like the xor we just find bits which are additive inverses of each other (i.e. they add up to give zero modulo $2^{120}$). And everything else follows, the binary tree, the pointers pointing back to the elements which made them and so on. Finally we have the algorithm we shall utilise to solve the problem.

One may ask, what are these "lists" we keep talking about, if you haven't realised yet. The lists $L_0, L_1, \cdots, L_{31}$. Are just all possible values of $H(i,n)$ for some $i$ and $n$ ranging across its entire range. Another question might be, but we need the sum to equal $T$ and not $0$?. Simple, just subtract $T$ from every element of one of the lists, find the answer and revert them back to their original state.  

The following is the code of the program, each step we discussed above, down to implementation of the binary tree is commented in the code below, you might think running this takes a lot of time and is resource intensive but it is not. On my system which is a `i5-12th gen` with 16 GB of RAM ran it in under a minute and gave us the answer. I have also implemented multi processing to make it faster. Run it yourself and you'll have the answer!
```
import hashlib
import sys
import numpy as np
from multiprocessing import Pool

# ----------------------------------------------------------------- constants ---
TARGET = int("0e7b7e0b4cf7a8308a1dd067f00c7f", 16)
LANES = 32                 # 2**5 lists  ->  the tree has height 5
LIST_SIZE = 1 << 21        # each lane's list holds nonces 0 .. 2**21 - 1
HI_MASK = (1 << 56) - 1    # the `hi` half only carries 56 bits (120 - 64)
U64 = (1 << 64) - 1


# ============================================================================
# STEP 1: make the lists
# ============================================================================
def hash_lane(lane):
    """
    Build ONE list: H(lane, n) for every nonce n in [0, 2**21).
    Returns (hi, lo) arrays. Position n in the arrays is nonce n (before sorting).
    Runs in a worker process so the 32 lanes can be hashed in parallel.
    """
    prefix = b"HP12|lane|" + bytes([lane])
    sha = hashlib.sha256
    # Hash every nonce; keep the first 15 bytes (= 120 bits) of each digest.
    raw = b"".join(sha(prefix + n.to_bytes(4, "big")).digest()[:15]
                   for n in range(LIST_SIZE))
    rows = np.frombuffer(raw, dtype=np.uint8).reshape(LIST_SIZE, 15)

    # Split each 15-byte big-endian number into hi (first 7 bytes) and lo (last 8).
    hi_bytes = np.zeros((LIST_SIZE, 8), dtype=np.uint8)
    hi_bytes[:, 1:] = rows[:, :7]                    # pad to 8 bytes so it fits a uint64
    lo_bytes = np.ascontiguousarray(rows[:, 7:])
    hi = hi_bytes.view(">u8").reshape(-1).astype(np.uint64)   # ">u8" = big-endian read
    lo = lo_bytes.view(">u8").reshape(-1).astype(np.uint64)
    return hi, lo


# ============================================================================
# Arithmetic helpers: addition mod 2**120 on (hi, lo) pairs
# ============================================================================
def add_mod_2_120(hi1, lo1, hi2, lo2):
    """(x + y) mod 2**120, element-wise, with the carry from lo passed into hi."""
    lo = lo1 + lo2                              # uint64 addition wraps mod 2**64 by itself
    carry = (lo < lo1).astype(np.uint64)        # wrapped around  <=>  a carry happened
    hi = (hi1 + hi2 + carry) & np.uint64(HI_MASK)   # mask keeps only 56 bits => mod 2**120
    return hi, lo


def sub_const(hi, lo, c):
    """(x - c) mod 2**120 for a Python-int constant c, done as x + (-c mod 2**120)."""
    neg = (-c) % (1 << 120)
    return add_mod_2_120(hi, lo, np.uint64(neg >> 64), np.uint64(neg & U64))


# ============================================================================
# STEP 4 (part a): which bits must cancel at each tree height
# ============================================================================
def window(height):
    """
    (offset, width) of the bits that this merge must make cancel.
    Heights 1-4 fix 21 new bits each: 0-20, 21-41, 42-62, 63-83 (low to high,
    because carries only travel UPWARD, so zeroed low bits are never disturbed).
    Height 5 (the root) fixes everything left: the top 36 bits, 84-119.
    """
    if height < 5:
        return 21 * (height - 1), 21
    return 84, 36


def key(hi, lo, height):
    """Extract that window of bits from every element, as a uint64 array."""
    off, w = window(height)
    mask = np.uint64((1 << w) - 1)
    if off + w <= 64:                           # window lies entirely inside lo
        return (lo >> np.uint64(off)) & mask
    if off >= 64:                               # window lies entirely inside hi
        return (hi >> np.uint64(off - 64)) & mask
    # window straddles the lo/hi boundary (bits 63-83): stitch the two halves together
    return ((lo >> np.uint64(off)) | (hi << np.uint64(64 - off))) & mask


# ============================================================================
# STEP 3: tree nodes. A Node is a whole LIST of values plus back-pointers.
# ============================================================================
class Node:
    """
    One list in the tree (a leaf = an original lane list, or a merged list).

    hi, lo     the values (partial sums), kept sorted by the NEXT merge's key
    height     0 for leaves, +1 for every merge above them
    nonces     leaves only: nonces[i] is the nonce that produced entry i
    left,right the two child Nodes this list was merged from (internal nodes)
    ia, ib     back-pointers: entry i = left entry ia[i] + right entry ib[i]
    """
    def __init__(self, hi, lo, height, nonces=None, left=None, right=None,
                 ia=None, ib=None):
        self.hi, self.lo, self.height = hi, lo, height
        self.nonces = nonces
        self.left, self.right = left, right
        self.ia, self.ib = ia, ib

    def sort_by(self, height_key):
        """
        Sort this list by the bit window the NEXT merge will match on.
        Sorting is what lets match_pairs use binary search instead of comparing
        every pair. The back-pointers (or nonces) are reordered the same way, so
        each entry keeps pointing at the right children.
        """
        order = np.argsort(key(self.hi, self.lo, height_key), kind="stable")
        self.hi, self.lo = self.hi[order], self.lo[order]
        if self.nonces is not None:
            self.nonces = self.nonces[order]
        else:
            self.ia, self.ib = self.ia[order], self.ib[order]

    # ------------------------------------------------------------------------
    # STEP 5: follow the back-pointers down to the leaves
    # ------------------------------------------------------------------------
    def nonces_below(self, idx):
        """
        Entry `idx` of this list was built from one entry of each child, which
        were built from entries of THEIR children, and so on down to the leaves.
        Return the nonces found there, in lane order (left subtree = lower lanes).
        """
        if self.nonces is not None:                         # reached a leaf
            return [int(self.nonces[idx])]
        return (self.left.nonces_below(self.ia[idx]) +      # recurse into left child
                self.right.nonces_below(self.ib[idx]))      # recurse into right child


def make_leaf(lane, hi, lo):
    """Wrap one lane's hashes as a leaf Node of the tree (height 0)."""
    # ------------------------------------------------------------------------
    # STEP 2: subtract TARGET from every element of ONE list (the last lane).
    # sum(x_i) == TARGET  <=>  sum(x_i) with TARGET removed from one term == 0.
    # Only this list is changed; each entry still remembers its own nonce, so the
    # shift never has to be undone.
    # ------------------------------------------------------------------------
    if lane == LANES - 1:
        hi, lo = sub_const(hi, lo, TARGET)
    leaf = Node(hi, lo, 0, nonces=np.arange(LIST_SIZE, dtype=np.uint32))
    leaf.sort_by(1)          # sort by the window the first merge (height 1) needs
    return leaf


# ============================================================================
# STEP 4 (part b): find all pairs whose window bits cancel (additive inverses)
# ============================================================================
def match_pairs(A, B, height):
    """
    Return index arrays (ia, ib) listing EVERY pair (A[ia[k]], B[ib[k]]) whose
    sum is 0 on this merge's bit window. Both lists are already sorted by that
    window's key, so each lookup is a binary search.
    """
    _, w = window(height)
    mask = np.uint64((1 << w) - 1)
    ka = key(A.hi, A.lo, height)
    kb = key(B.hi, B.lo, height)                # sorted ascending
    # The partner key that makes ka + kb == 0 (mod 2**w): the ADDITIVE inverse
    # -ka mod 2**w. This is NOT a bitwise NOT; it equals (~ka) + 1 in w bits.
    want = (np.uint64(0) - ka) & mask
    # For every element of A, the matching elements of B form a contiguous range
    # [left, right) in the sorted list B.
    left = np.searchsorted(kb, want, side="left")
    right = np.searchsorted(kb, want, side="right")
    counts = right - left                       # how many partners each A element has
    # Expand those ranges into flat index arrays without a Python loop:
    ia = np.repeat(np.arange(len(ka)), counts)                   # A index, once per match
    starts = np.repeat(np.cumsum(counts) - counts, counts)       # start of each group
    ib = np.arange(len(ia)) - starts + np.repeat(left, counts)   # B index within its range
    return ia, ib


def merge(A, B):
    """
    STEP 3 + 4: merge two lists into their parent in the tree.
    Each parent entry = (an A entry) + (a B entry) whose sums cancel on the window.
    """
    height = A.height + 1
    ia, ib = match_pairs(A, B, height)
    # Full 120-bit sum of every matched pair (low bits on this window are now 0).
    hi, lo = add_mod_2_120(A.hi[ia], A.lo[ia], B.hi[ib], B.lo[ib])
    # The children's VALUES are no longer needed -- only their pointers/nonces are,
    # for step 5. Dropping them keeps memory small.
    A.hi = A.lo = B.hi = B.lo = None
    # Record back-pointers: parent entry k came from A[ia[k]] and B[ib[k]].
    node = Node(hi, lo, height, left=A, right=B,
                ia=ia.astype(np.uint32), ib=ib.astype(np.uint32))
    if height < 5:
        node.sort_by(height + 1)    # prepare for the next level's matching window
    # At height 5 (the root) every entry has a full 120-bit sum of exactly 0:
    # the root's entries ARE the candidate solutions.
    return node


# ============================================================================
# Verification and the main driver
# ============================================================================
def check(nonces):
    """
    Independent check using plain hashlib, no numpy and no tree:
    the nonces must be 32 distinct values and the real sum must equal TARGET.
    (The algorithm guarantees the sum; distinctness is the challenge's extra rule.)
    """
    if len(set(nonces)) != LANES:
        return False
    total = sum(int.from_bytes(hashlib.sha256(
        b"HP12|lane|" + bytes([i]) + n.to_bytes(4, "big")).digest()[:15], "big")
        for i, n in enumerate(nonces))
    return total % (1 << 120) == TARGET


def main():
    # STEP 3 (shape of the tree): merge like a binary counter. Whenever the two
    # newest nodes on the stack have the same height, merge them. This builds the
    # complete height-5 tree while keeping only a few lists alive at any moment.
    stack = []
    with Pool() as pool:
        # STEP 1 (in parallel): hash the 32 lanes in separate processes; imap gives
        # the results back in lane order, which keeps lanes in the right tree slots.
        for lane, (hi, lo) in enumerate(pool.imap(hash_lane, range(LANES))):
            print(f"lane {lane} hashed", file=sys.stderr, flush=True)
            stack.append(make_leaf(lane, hi, lo))                 # STEP 2 happens inside
            while len(stack) >= 2 and stack[-1].height == stack[-2].height:
                right, left = stack.pop(), stack.pop()
                stack.append(merge(left, right))                  # STEPS 3 + 4
                print(f"merged to height {stack[-1].height}: "
                      f"{len(stack[-1].ia)} entries", file=sys.stderr, flush=True)

    root = stack[0]            # one node left: the root, about 64 candidate sums of 0
    # STEP 5: unwind each candidate to its 32 nonces; print the first that verifies.
    for idx in range(len(root.ia)):
        nonces = root.nonces_below(idx)
        if check(nonces):
            print(",".join(f"{n:06x}" for n in nonces))           # submission format
            return
    print("no valid solution (nonce clash)", file=sys.stderr)


if __name__ == "__main__":
    main()
```

Thanks for reading my write-up, amazing challenge from the team at idkCTF, had fun solving it! 
