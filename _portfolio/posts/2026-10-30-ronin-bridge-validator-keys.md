---
layout: post
title: "Ronin Bridge: Five Keys, $600 Million, Six Days Unnoticed"
date: 2026-10-30
categories: [Blockchain Security]
tags: [cross-chain-bridge, key-management, social-engineering, incident-analysis]
author: Anik Tahabilder
---
On March 23, 2022, attackers withdrew 173,600 ETH and 25.5 million USDC from the Ronin bridge, which served the game Axie Infinity. Reported values range from about $540 million to over $600 million depending on the day's prices. Nobody noticed for six days, until a user could not withdraw their funds on March 29.

## How Ronin's bridge worked

Ronin used nine validators. Any withdrawal signed by at least five of them was accepted. Four of the nine validators were run by Sky Mavis, the company behind Axie Infinity.

## How the attack worked

The attackers did not exploit a smart contract bug. They obtained private keys.

- They compromised Sky Mavis systems and got the four Sky Mavis validator keys. Later reporting described the entry point as a social-engineering lure aimed at an employee.
- They needed one more signature. In late 2021, to handle heavy traffic, the Axie DAO had allowed Sky Mavis to sign on its behalf. That arrangement ended, but the permission was never revoked. The attackers used it to get the fifth signature.

With five of nine, the attackers signed two withdrawals and emptied the bridge.

## Attribution

The FBI and the U.S. Treasury attributed the attack to North Korea's Lazarus Group, and Treasury sanctioned an address used to receive the funds.

## Root cause

The design was a five-of-nine multisig, but in practice one organization controlled or could act for five keys. That made it a single point of failure. The forgotten temporary permission turned "four keys at one company" into "enough keys at one company."

## What it teaches

1. **Count who controls keys, not how many keys exist.** Decentralization on paper means little if one company can sign for a majority.
2. **Make temporary permissions expire.** Emergency access should end automatically, not depend on someone remembering to remove it.
3. **Monitor large outflows in real time.** Six days of silence is a monitoring failure, separate from the key compromise.
4. **Train for targeted social engineering,** because state-backed groups invest heavily in it.

## Sources

- [Ronin: Community alert, Ronin validators compromised](https://roninchain.com/blog/posts/community-alert-ronin-validators-6513cc78a5edc1001b03c366)
- [Ronin: Back to building, Ronin security breach postmortem](https://roninchain.com/blog/posts/back-to-building-ronin-security-breach-6513cc78a5edc1001b03c364)
- [Elliptic: North Korea's Lazarus Group identified as exploiters behind the Ronin bridge heist](https://www.elliptic.co/insights/north-koreas-lazarus-group-identified-as-exploiters-behind-540-million-ronin-bridge-heist)
