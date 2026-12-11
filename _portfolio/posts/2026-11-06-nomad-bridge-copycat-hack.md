---
layout: post
title: "Nomad Bridge: The Hack Anyone Could Copy and Paste"
date: 2026-11-06
categories: [Blockchain Security]
tags: [cross-chain-bridge, initialization, smart-contracts, incident-analysis]
author: Anik Tahabilder
---
On August 1, 2022, the Nomad bridge lost about $190 million in a few hours. What made it unusual was not one clever attacker but hundreds of copycats. Once the first exploit transaction was public, anyone could copy it, replace the recipient address with their own, and withdraw funds. Researchers counted around 300 addresses taking part.

## How Nomad verified messages

Nomad's `Replica` contract on each chain accepted messages only if they belonged to a trusted Merkle root, which proves the message was really sent on the other chain. Messages that had not been proven were stored with a default value of zero.

## How the attack worked

A routine upgrade on June 21, 2022 initialized the contract's trusted root to `0x00`. That meant the zero root was marked as acceptable.

But zero was also the default value for any message that had never been proven. When the contract checked whether an unproven message's root was acceptable, it looked up zero, found it trusted, and processed the message. In effect, every message was valid.

So an attacker could submit a withdrawal that was never sent from the other chain, and the bridge paid it out. The first attackers' transactions showed everyone exactly how.

## Aftermath

Some of the people who copied the exploit were white hats who withdrew funds to protect them. By mid-August, over $33 million had been returned to Nomad, and Nomad offered returners a 10% bounty.

## Root cause

A configuration value set during deployment collided with Solidity's default value for unset data. The code had been audited, but the dangerous state came from how it was initialized. In Solidity, a mapping returns zero for any key that was never written, so treating zero as meaningful is risky.

## What it teaches

1. **Never use the default value as a valid state.** If zero means "not set," zero must never also mean "trusted."
2. **Test upgrades and initialization as carefully as the code,** including the exact values used on deployment.
3. **Assume exploits are public.** On a public chain, the first attack is a tutorial for everyone else, so incident response has to be measured in minutes.
4. **Build a pause switch,** with clear rules for who can use it and when.

## Sources

- [Nomad: Nomad bridge hack root cause analysis](https://medium.com/nomad-xyz-blog/nomad-bridge-hack-root-cause-analysis-875ad2e5aacd)
- [Coinbase: Nomad bridge incident analysis](https://www.coinbase.com/blog/nomad-bridge-incident-analysis)
- [The Block: Nomad's exploit drew a feeding frenzy of 300 addresses](https://www.theblock.co/post/160851/nomads-190-million-bridge-exploit-drew-hacking-feeding-frenzy-of-300-addresses)
