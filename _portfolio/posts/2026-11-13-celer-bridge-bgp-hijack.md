---
layout: post
title: "Celer Bridge: A Three-Hour BGP Hijack of Amazon Address Space"
date: 2026-11-13
categories: [Network Security]
tags: [bgp, rpki, routing-security, cross-chain-bridge]
author: Anik Tahabilder
---
On August 17, 2022, attackers hijacked a block of Amazon IP addresses to attack users of Celer Network's cBridge. For about three hours, some users who opened the bridge website were told to send funds to attacker-controlled contracts. Coinbase's threat intelligence team counted 32 victims and about $235,000 in losses.

The amount is small compared with other hacks in this series, but the technique matters. Like KLAYswap, it shows that a perfectly secure smart contract can still lose users' money if the network path to the website is compromised.

## How the attack worked

The cBridge front end fetched a configuration file from a server hosted on Amazon Web Services. That file listed which bridge contract address to use on each chain.

1. The attackers announced a small, specific block of Amazon's address space (a `/24`). Amazon announced a much larger block that contained it. BGP prefers the most specific route, so networks that accepted the attacker's announcement sent that traffic to the attacker.
2. The attackers served a modified configuration that pointed users to malicious contracts.
3. Victims approved and sent tokens to those contracts.

Amazon started announcing the same `/24` itself about three hours after the hijack began, which pulled the traffic back.

## Why RPKI did not stop it

Amazon had published RPKI data (a ROA) for its address space. RPKI route origin validation checks whether the network originating a route is allowed to. Analyses of this incident note that the hijacked route appeared to carry Amazon's own network as its origin, and that a ROA with a tighter maximum prefix length could have helped. Origin validation is very effective against accidents, and less so against an attacker who forges the path.

## What it teaches

1. **Front-end configuration is security-critical.** Contract addresses should be built into the signed front-end bundle or checked against an on-chain registry, not loaded from a server at runtime.
2. **Publish tight ROAs.** Set the maximum prefix length to what you actually announce, so more-specific hijacks are invalid.
3. **Monitor your prefixes.** Public BGP monitoring can alert you within minutes when someone else announces your space, instead of hours.
4. **Path validation is the next step.** Approaches that check the whole route, such as BGPsec, ASPA, or the blockchain-based validation I work on in BGP-Sentry, aim to close the gap origin validation leaves.

## Sources

- [Coinbase: Celer Bridge incident analysis](https://www.coinbase.com/blog/celer-bridge-incident-analysis)
- [Kentik: BGP hijacks targeting cryptocurrency services](https://www.kentik.com/blog/bgp-hijacks-targeting-cryptocurrency-services/)
- [APNIC Blog: What can be learned from BGP hijacks targeting cryptocurrency services?](https://blog.apnic.net/2022/11/07/what-can-be-learned-from-bgp-hijacks-targeting-cryptocurrency-services/)
