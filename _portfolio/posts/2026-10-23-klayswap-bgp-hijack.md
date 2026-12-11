---
layout: post
title: "KlaySwap: Stealing Crypto by Hijacking Internet Routes"
date: 2026-10-23
categories: [Network Security]
tags: [bgp, routing-security, supply-chain, incident-analysis]
author: Anik Tahabilder
---
On February 3, 2022, attackers stole about $1.9 million from users of KLAYswap, a decentralized exchange in South Korea. They never touched KLAYswap's smart contracts or servers. Instead they hijacked internet routing so that a JavaScript file KLAYswap loaded from another company came from them instead.

This incident is close to my own research on BGP security, because it shows how a routing attack becomes a financial one.

## Some background on BGP

The internet is made of networks called autonomous systems (ASes), and BGP is how they tell each other which IP addresses they can reach. BGP largely trusts what networks announce. If a network claims an IP range that belongs to someone else, other networks may send that range's traffic to it.

## How the attack worked

KLAYswap's web app loaded a JavaScript SDK, `kakao.min.js`, from `developers.kakao.com`, run by Kakao, a large Korean tech company.

1. The attackers, using an autonomous system (AS9457), announced the IP addresses that served `developers.kakao.com`. For a few hours, part of the internet sent requests for that host to the attackers.
2. Shortly before, they had obtained a valid TLS certificate for the domain. Automated certificate checks confirm you control a domain by reaching it over the network, and the attackers now controlled where that traffic went.
3. They served a modified `kakao.min.js`. It behaved normally for everyone except KLAYswap users, for whom it slipped in a transaction approving the attackers to spend the user's tokens.

Users saw the real KLAYswap site, with a valid padlock, and signed what looked like normal transactions.

## Root cause

Three kinds of trust stacked up: routing trust (BGP accepted the false announcement), certificate trust (domain validation passed because routing was compromised), and supply-chain trust (KLAYswap ran a third-party script with full access to the page).

## What it teaches

1. **Pin third-party scripts** with Subresource Integrity hashes, or host them yourself, so a changed file is refused by the browser.
2. **Network operators should deploy RPKI** and drop invalid routes, and domain owners should publish route origin data for their prefixes.
3. **Certificate authorities should validate domains from several network locations,** which makes a local hijack much harder to exploit.
4. **Wallets should show what an approval really grants.** An unlimited token approval to an unknown address is a red flag that a user can catch.

## Sources

- [S2W: Post-mortem of the KLAYswap incident through BGP hijacking](https://medium.com/s2wblog/post-mortem-of-klayswap-incident-through-bgp-hijacking-en-3ed7e33de600)
- [Princeton CITP: Attackers exploit fundamental flaw in the web's security](https://blog.citp.princeton.edu/?p=16422)
- [APNIC Blog: What can be learned from BGP hijacks targeting cryptocurrency services?](https://blog.apnic.net/2022/11/07/what-can-be-learned-from-bgp-hijacks-targeting-cryptocurrency-services/)
