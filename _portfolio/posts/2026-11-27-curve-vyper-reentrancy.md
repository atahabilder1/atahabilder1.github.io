---
layout: post
title: "Curve and Vyper: When the Compiler Broke the Reentrancy Lock"
date: 2026-11-27
categories: [Blockchain Security]
tags: [vyper, reentrancy, compiler-bugs, incident-analysis]
author: Anik Tahabilder
---
On July 30, 2023, attackers drained several Curve Finance liquidity pools, along with pools used by Alchemix, JPEG'd and Metronome. Estimates of the total ranged from about $47 million in early reports to around $70 million. The contracts' code looked correct. The bug was in the compiler.

## The bug

Curve's pools are written in Vyper, a Python-like smart contract language. Vyper has a `@nonreentrant` decorator that is meant to block reentrancy, where an outside contract calls back into a function before the first call has finished.

Vyper versions 0.2.15, 0.2.16 and 0.3.0 had a bug in how they implemented this lock. Functions that were supposed to share one lock could each get their own, so the protection against reentering a different function did not work. The Vyper team confirmed the affected versions after the attack.

## How the attack worked

The vulnerable pools held native ETH. When a pool sends ETH to a user, the user's contract code runs before the pool's function finishes. In the attacks, that moment was used to call back into another pool function, such as adding liquidity, while the pool's internal balances were in an intermediate state. The pool then priced LP tokens using inconsistent numbers, and the attacker withdrew more than they put in.

Normally `@nonreentrant` would have blocked the callback. With the broken lock, it did not.

## The response

White hats and MEV bots front-ran some of the attacks, and some funds were returned. Reports put the final net loss well below the gross total after recoveries. The exploit also caused market stress around the CRV token because of large loans backed by CRV.

## Root cause

Developers relied on a language feature for safety, and the compiler did not implement it correctly in specific versions. Audits of the source code could not find a bug that only existed in the compiled bytecode.

## What it teaches

1. **The compiler is part of your trusted code.** Pin compiler versions, follow their security advisories, and record which deployed contracts were built with which version.
2. **Test the bytecode, not just the source.** Fuzzing and invariant tests against deployed contracts can catch behavior the source code does not show.
3. **Defense in depth for reentrancy:** update state before external calls (checks-effects-interactions) even when a lock is present.
4. **Native ETH transfers hand control to the receiver.** Treat every ETH send as an external call.

## Sources

- [Halborn: Explained, the Vyper bug hack](https://halborn.com/blog/post/explained-the-vyper-bug-hack-july-2023)
- [CertiK: Vyper incident analysis](https://www.certik.com/resources/blog/2qbPMcyJpR5UfoKrcjWxlQ-vyper-incident-anaylsis)
- [Cointelegraph: Curve-Vyper exploit, the whole story so far](https://cointelegraph.com/news/curve-vyper-exploit-whole-story-so-far)
