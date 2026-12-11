---
layout: post
title: "Wormhole: 120,000 ETH Minted From a Signature Nobody Checked"
date: 2026-10-16
categories: [Blockchain Security]
tags: [cross-chain-bridge, solana, signature-verification, incident-analysis]
author: Anik Tahabilder
---
On February 2, 2022, an attacker minted 120,000 wrapped ETH on Solana through the Wormhole bridge without depositing any ETH. The stolen tokens were worth about $320 million. It was the largest hack Solana had seen and, at the time, the second-largest in DeFi.

## How Wormhole works

Wormhole moves assets between chains using a group of validators called guardians. When someone locks ETH on Ethereum, the guardians sign a message saying so. On Solana, the bridge program checks those signatures and mints the same amount of wrapped ETH. The whole system's safety depends on that signature check.

## How the attack worked

On Solana, signature checks are done by a separate built-in program, and the bridge confirms that the check happened by reading the instructions in the current transaction from a special system account. The Wormhole program used a deprecated helper function to read that account, and the helper did not verify that the account passed in was the real system account.

The attacker passed in a fake account containing fake data that said, in effect, "the signatures were verified." The bridge believed it, accepted a forged guardian approval, and minted 120,000 wETH to the attacker. The attacker bridged most of it back to Ethereum as real ETH and swapped the rest on Solana.

## The response

Wormhole patched the program and took the bridge back online the next day. Jump Crypto, a major backer of Wormhole, replaced the 120,000 ETH so that every wrapped ETH remained backed one-to-one. Wormhole also publicly offered the attacker a $10 million bounty to return the funds.

## Root cause

An input that should have been trusted only if it was a specific system account was accepted without checking its address. On Solana, programs receive accounts as inputs, and every account must be validated: who owns it, what its address is, and what type it is. Missing one of those checks is a classic Solana bug.

## What it teaches

1. **Validate every account a Solana program receives,** especially system accounts, using the current, non-deprecated APIs.
2. **Watch for deprecation warnings in security-critical code.** A fix for this pattern already existed upstream.
3. **Bridges concentrate risk.** One bug in the verification path puts every locked asset at risk at once.

## Sources

- [CertiK: Wormhole bridge exploit incident analysis](https://www.certik.com/resources/blog/wormhole-bridge-exploit-incident-analysis)
- [Halborn: Explained, the Wormhole hack](https://www.halborn.com/blog/post/explained-the-wormhole-hack-february-2022)
- [TechCrunch: Wormhole confirms exploiter stole $320 million](https://techcrunch.com/2022/02/03/blockchain-bridge-wormhole-confirms-that-exploiter-stole-320-million-worth-of-crypto-assets)
