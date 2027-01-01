---
layout: default
title: "Stale Cookies"
type: writeup
categories: [web]
permalink: /writeups/:categories/:title/
date: 2026-12-31 
description: ""
event: "idkCTF 2026"
---

__Challenge Name__: Stale Cookies

__Challenge Description__:
```
[https://idkthectf-stale-cookies.chals.io/](https://idkthectf-stale-cookies.chals.io/)
```

__Challenge Category__: Web

__Points__: 100

__Solves__: 235

#### Solution Development
The website is a simple cookie purchase site in which you can login, though we have been given no username or password, their also seems to be a staff login which we aren't able to access directly as seen below,

![Selection_1583.png](/assets/images/stale_cookie1.png)

Looking at `robots.txt` we also see that their is a `/flag` endpoint, visiting it we get the following raw text,
```
{
  "flag": "nope. but since you asked nicely, here's how we bake our cookies",
  "recipe": "cookie = ((int.from_bytes(base64(session_json), 'big') ^ xor_key) * multiplier) % modulus",
  "xor_key": "35341521861937235733849318400999656064604356390271799997348150712339259650326971802171106790618918724992370703063144136334652292100754771020573946252925788634905489223277405996091823139674617055409534853588294015367362559487727468840252363116927203203897347958043900153051821272622558022589911599920232167902",
  "multiplier": "6128986361336682059488387370452291685341769203327517698955242615158372698576187878661572160011335443600062017447182510781176246146279082629413041393315856879024970704235818389899685621144524265834950569342573889233236008443071301819919920107882885692849557192074431583070186562171198105671731327229610960243216914808800349380351390146761526029912814060678944802559223080895338186667330",
  "modulus": "10407932194664399081925240327364085538615262247266704805319112350403608059673360298012239441732324184842421613954281007791383566248323464908139906605677320762924129509389220345773183349661583550472959420547689811211693677147548478866962501384438260291732348885311160828538416585028255604666224831890918801847068222203140521026698435488732958028878050869736186900714720710555703168729087"
}
```
So this seems to be how the website assigns us cookies, when you visit the website for the first time it assign's you a `session` cookie which looks like this:
```
Cookie: session=3678634775818427537204321054769393106883549627692341266405123993276498125029337489979444062427780587654056114045617401696636170344514906148026818823289797970045848166961380328578602752608388984437702271753549631366249277306043043942704309528849943567126609517066391938264412868884491130410001079775686692660395373276912282358457756273088693375412451930105357250402336442750048631292073
```
So from this we can see that reversing the above cookie recipe we can find some "session_json", the above recipe is reversible. Why?, well if you know the math fact that multiplication mod n is reversible if the modulus and the multiplier have a GCD of 1, even if you don't you can just use  `pow` to find the modular inverse after which just xor with the same key and you can get the "session_json", which ends up being,
```
{"user": "guest", "admin": false}
```
Great, so we can forge cookies, change the json to `{"user": "admin", "admin": true}` and running the recipe in forward to get the cookie we get
```
4568985663905142651430036753876686411058296869719955393638973319714129162777367433794405888882201882185501243469625578752886101282206750080130103258652028432851004989237656763308906395288922958105322689514395990340285744500535139920993975193555604896612969117136431900834817406639264851748943056317921800194195855250812586362521638349337248440574104737865575636195085290683357246164454
```
But if you put this into the session cookie and visit /admin with this you are met with the following page,

![Selection_1584.png](/assets/images/stale_cookie2.png)

Looking at the headers for the response you can see that this page seems to be coming from a Cache rather than the actual server, if you change `/admin` to `/admin?a` or `/admin?b` you get the actual flag since the cache only checks for the `/admin` in the URL string,

![Selection_1585.png](/assets/images/stale_cookie3.png)

Which is the flag!
