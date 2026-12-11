---
layout: post
title: "SolarWinds SUNBURST: When the Update Is the Attack"
date: 2026-09-18
categories: [Network Security]
tags: [supply-chain, solarwinds, apt, incident-analysis]
author: Anik Tahabilder
---
In December 2020, FireEye was investigating a break-in on its own network and traced it to a routine software update. The update was for SolarWinds Orion, a network monitoring product used by thousands of companies and U.S. government agencies, and it contained a backdoor that FireEye named SUNBURST. SolarWinds later told the SEC that fewer than 18,000 of its customers may have installed the poisoned update.

## What happened

The attackers did not break into Orion customers one by one. They broke into SolarWinds' build environment and inserted malicious code into Orion itself, so the backdoor shipped inside updates that were built and signed by SolarWinds. Affected versions ran from Orion 2019.4 through 2020.2.1 HF1. U.S. officials have said the intrusion into SolarWinds may date back to early 2019.

On December 13, 2020, CISA issued Emergency Directive 21-01, ordering federal civilian agencies to disconnect or power down affected Orion servers. The U.S. government later attributed the campaign to Russia's foreign intelligence service.

## How the attack worked

- **Compromise the build, not the source.** The malicious code was injected while Orion was being compiled, which made it hard to spot in a normal code review.
- **Stay quiet.** After installation, SUNBURST waited for days before doing anything, then disguised its traffic as legitimate Orion activity.
- **Choose targets carefully.** Most of the thousands of infected installations were never used further. The attackers moved on to a much smaller set of high-value victims, including several federal agencies and around a hundred private companies.

## Root cause

Customers trusted Orion updates because they were signed by the vendor. That trust was correct about who built the software, and wrong about what was in it. A code signature proves where a file came from, not that the build process producing it was clean.

## What it teaches

1. **Protect the build pipeline like production.** Isolated build machines, reproducible builds, and comparing outputs from independent builds would make a silent injection far harder.
2. **Limit what monitoring tools can reach.** Network management software usually has broad access, so a compromise of it is a compromise of everything it can see.
3. **Watch outbound traffic from trusted servers.** SUNBURST still had to call home. Unusual DNS and HTTPS traffic from a server that normally talks to few hosts is a signal worth alerting on.

The same lesson shows up again in crypto: in the 2025 Bybit theft, the attackers again went through a trusted supplier instead of attacking the target directly.

## Sources

- [CISA: Supply chain compromise and Emergency Directive 21-01](https://www.cisa.gov/supply-chain-compromise)
- [CISA Alert AA20-352A](https://www.cisa.gov/uscert/ncas/alerts/aa20-352a)
- [ODNI/NCSC: SolarWinds Orion Software Supply Chain Attack (PDF)](https://www.dni.gov/files/NCSC/documents/SafeguardingOurFuture/SolarWinds%20Orion%20Software%20Supply%20Chain%20Attack.pdf)
