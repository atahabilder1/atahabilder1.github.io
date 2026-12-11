---
layout: post
title: "Colonial Pipeline: One Old VPN Password and a Fuel Shortage"
date: 2026-09-25
categories: [Network Security]
tags: [ransomware, critical-infrastructure, authentication, incident-analysis]
author: Anik Tahabilder
---
On May 7, 2021, the DarkSide ransomware group attacked Colonial Pipeline, which carries a large share of the fuel used on the U.S. East Coast. Colonial shut the pipeline down as a precaution, and the shutdown led to panic buying and empty gas stations across several states. The company paid a ransom of 75 bitcoin, worth about $4.4 million at the time.

## What happened

According to Colonial's CEO, the attackers got in through a legacy VPN account that was no longer supposed to be in use. They logged in with a valid password. In testimony to Congress, Colonial's leadership said that account was not protected by multi-factor authentication.

The ransomware hit Colonial's business IT systems. The company stopped pipeline operations because it could not be sure the attack would stay out of operational systems, and because billing and scheduling depended on the affected IT.

## The recovery

On June 7, 2021, the U.S. Department of Justice announced it had seized 63.7 bitcoin of the ransom from a wallet used by the attackers. Because bitcoin's price had fallen, that was worth about $2.3 million, roughly half of what Colonial paid. The FBI was able to do this because it obtained the key for the wallet that received the funds.

## Root cause

This was not a sophisticated technical exploit. An account nobody was using still existed, it accepted a password alone, and the password had leaked. Every one of those three conditions is common, and the combination was enough.

## What it teaches

1. **Inventory and remove remote access.** Old VPN accounts, test accounts, and former employees' credentials are the easiest doors into a network. If nobody owns an account, delete it.
2. **Require MFA on every remote entry point,** with no exceptions for "legacy" systems.
3. **Separate IT from operational technology,** and plan in advance how to keep the physical operation running when business systems are down. Colonial's shutdown was a precaution, and the disruption came from that decision as much as from the malware.
4. **Ransom payments can sometimes be traced.** Bitcoin moves on a public ledger, which is how part of this one was recovered.

## Sources

- [U.S. DOJ: Department of Justice seizes $2.3 million in cryptocurrency paid to DarkSide](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)
- [U.S. DOJ: Deputy Attorney General Monaco's remarks on the DarkSide attack](https://www.justice.gov/opa/speech/dag-monaco-delivers-remarks-press-conference-darkside-attack-colonial-pipeline)
- [NPR: U.S. retrieves some of the Colonial Pipeline ransom](https://www.npr.org/2021/06/07/1004050873/u-s-retrieves-some-of-the-colonial-pipeline-ransom)
