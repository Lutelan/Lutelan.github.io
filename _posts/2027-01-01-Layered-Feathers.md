---
layout: default
title: "Layered Feathers"
type: writeup
categories: [crypto]
permalink: /writeups/:categories/:title/
date: 2027-01-01
description: "cipher stacking"
event: "idkCTF 2026"
---

__Challenge Name__: Layered Feathers

__Challenge Description__:
```
Some feathers got lost in the sauce can you find them?
```
__Challenge Category__: Cryptography

__Points__: 200 

__Solves__: 178
#### Solution Development
The challenge provides us a `chall.txt` which contains the following text
```
NTEgNjUgMzIgNTEgNTMgMzIgNTEgNjcgMzIgNTIgNzAgMzIgNTEgNTEgMzIgNTQgNDggMzIgNTIgNTQgMzIgNTEgNTMgMzIgNTMgNzAgMzIgNTEgNTUgMzIgNTUgNTAgMzIgNTEgNDggMzIgNTEgNTUgMzIgNTQgNTMgMzIgNTEgNTAgMzIgNTIgNTYgMzIgNTEgNTcgMzIgNTEgNTQgMzIgNTIgNTQgMzIgNTEgNDggMzIgNTEgNTUgMzIgNTQgNDggMzIgNTIgNDggMzIgNTEgNTIgMzIgNTEgNjcgMzIgNTEgNDggMzIgNTIgNTYgMzIgNTIgNDggMzIgNTEgNTYgMzIgNTEgNTQgMzIgNTIgNTYgMzIgNTEgNTcgMzIgNTEgNTQgMzIgNTIgNTQgMzIgNTMgNDk=
```
One a first glance this looks like obvious base64, opening Cyberchef and using the _From Base64_ ingredient in it we get,
```
51 65 32 51 53 32 51 67 32 52 70 32 51 51 32 54 48 32 52 54 32 51 53 32 53 70 32 51 55 32 55 50 32 51 48 32 51 55 32 54 53 32 51 50 32 52 56 32 51 57 32 51 54 32 52 54 32 51 48 32 51 55 32 54 48 32 52 48 32 51 52 32 51 67 32 51 48 32 52 56 32 52 48 32 51 56 32 51 54 32 52 56 32 51 57 32 51 54 32 52 54 32 53 49
```
Now this is just a bunch of decimal values, interpreting them as such using _From Decimal_ we get,
```
3A 35 3C 4F 33 60 46 35 5F 37 72 30 37 65 32 48 39 36 46 30 37 60 40 34 3C 30 48 40 38 36 48 39 36 46 51
```
This is now just hex bytes, interpreting using _From Hex_ we get,
```
:5<O3`F5_7r07e2H96F07`@4<0H@86H96FQ
```

If you don't know what this is, this looks very much like a Rot47 encoding, decoding it using Rot47 we get,
```
idk~b1ud0fC_f6awheu_f1ock_wogewheu"
```

This looks pretty correct and seems to say "birds of feather flock together" or something, but still seems off, every single character after `idk` is 3 numbers too high for example `~` is decimal 176 in ASCII and `{` is decimal 173. Using this for every single weird letter and some common sense we get,
```
idk{b1rd0f@_f3ather_f1ock_together}
```
Which is the flag!, fun little challenge with multiple layers!
