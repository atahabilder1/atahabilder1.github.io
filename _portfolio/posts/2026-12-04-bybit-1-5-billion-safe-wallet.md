---
layout: post
title: "Bybit: The $1.5 Billion Theft Through a Wallet Interface"
date: 2026-12-04
categories: [Blockchain Security]
tags: [multisig, supply-chain, wallet-security, incident-analysis]
author: Anik Tahabilder
---
On February 21, 2025, attackers stole about $1.5 billion in ETH from Bybit, one of the largest crypto exchanges. It is the largest crypto theft on record. Bybit's own systems were not breached, and the multisig smart contract worked as designed. The attackers changed what the signers saw.

## How Bybit's cold wallet worked

Bybit kept a large amount of ETH in a cold wallet secured by a Safe multisig. Moving funds required several Bybit signers to approve a transaction. They reviewed and signed transactions through the Safe{Wallet} web interface.

## How the attack worked

1. **Compromise the supplier.** According to Safe, the attackers compromised a Safe{Wallet} developer's computer, reportedly through a malicious project downloaded on February 4, 2025. From there they used the developer's cloud session tokens to get around multi-factor authentication.
2. **Plant targeted code.** On February 19, they replaced a JavaScript file served by the Safe{Wallet} web app with a malicious version. It activated only for Bybit's cold wallet.
3. **Change the transaction, not the screen.** When Bybit's signers started a routine transfer on February 21, the interface showed them the expected transaction, but what they actually signed was different: a call that replaced the wallet's contract logic with the attacker's. With control of the wallet, the attackers moved out the ETH.

The malicious file was then quickly swapped back.

## Attribution and laundering

The FBI attributed the theft to North Korea, to a group it tracks as TraderTraitor. The stolen ETH was rapidly split up and swapped, and Bybit's CEO reported that most of it had been converted to bitcoin within weeks. Only a small fraction was frozen.

## Root cause

The signers' security depended on a web interface they did not control. Several people approved the transaction, but they all saw it through the same compromised software, so multiple signatures did not provide independent checks. Approving data you cannot read yourself is often called "blind signing."

## What it teaches

1. **Verify the raw transaction on an independent device.** Hardware wallets should show the decoded call, and signers should check the destination, the function, and especially any `delegatecall`.
2. **Use diverse signing paths.** Different signers using different software makes a single front-end compromise much less powerful.
3. **Simulate before signing.** A simulation showing "wallet logic replaced" would have stopped this.
4. **Developer machines are production.** The attack started with one laptop and stolen cloud sessions, which is the same supply-chain lesson as SolarWinds, five years later.

## Sources

- [FBI: North Korea responsible for $1.5 billion Bybit hack (IC3 PSA I-022625)](https://www.ic3.gov/PSA/2025/psa250226)
- [The Hacker News: Bybit hack traced to Safe{Wallet} supply chain attack](https://thehackernews.com/2025/02/bybit-hack-traced-to-safewallet-supply.html)
- [Wilson Center: The Bybit heist, what happened and what now?](https://www.wilsoncenter.org/article/bybit-heist-what-happened-what-now)
