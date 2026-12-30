---
layout: problem
lang: en
section: problems
problem: true
report: shortp2p_security_en
title: "Security of ShortP2P and TorgLink"
kicker: "Security report"
summary: "A static code review of the ShortP2P protocol at commit 58a7b41: 16 findings, 5 of them high severity. ShortP2P is the TorgLink messenger protocol; the findings also apply to the TorgLink/ShortP2P stack. No critical vulnerabilities at the remote code execution level were found, but the handshake does not authenticate the initiator, X25519 is not bound to Ed25519, there is no forward secrecy, and ML-KEM is wired in only as a label."
date: "2026-12-30"
date_display: "30.12.2026"
commit: "58a7b41"
commit_date: "27.11.2026"
findings: 16
high_count: 5
meta_title: "Security of ShortP2P and TorgLink — TorgLink"
meta_description: "A static code review of the ShortP2P protocol at commit 58a7b41: 16 findings, 5 of them high severity. ShortP2P is the TorgLink messenger protocol; the findings also apply to the TorgLink/ShortP2P stack. No critical vulnerabilities at the remote code execution level were found, but the handshake does not authenticate the initiator, X25519 is not bound to Ed25519, there is no forward secrecy, and ML-KEM is wired in only as a label."
permalink: /torglink/problems/shortp2p-security/
---
