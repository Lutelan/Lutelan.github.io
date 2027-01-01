---
layout: default
title: "fortnite world tour 1"
type: writeup 
categories: [osint]
permalink: /writeups/:categories/:title/
date: 2027-01-01
description: "geolocation"
event: "idkCTF 2026"
---

__Challenge Name__: fortnite world tour 1

__Challenge Description__: 
```
i really like fortnite and im trying to find really cool places around the world. i heard theres a place named after a fortnite location near here! can you tell me where i am? Flag format: idk{fortnite_location_state}
```

__Challenge Category__: OSINT

__Points__: 100

__Solves__: 137

#### Solution Development
The challenge gives us the following image

![image](/assets/images/fortnite-chal.png)

The signage looks american/canadian, instead of going through the locations in america which are named after fortnite locations I did the reverse looking for locations in america which have names similar to that of fortnite locations since this reduces the search space. I landed upon, the location, Paradise Palms, Florida.

Looking it up on google earth I verified that it was the location in the image, giving us the flag to be: `idk{paradise_palms_florida}`

