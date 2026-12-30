---
layout: problem
lang: zh
section: problems
problem: true
report: shortp2p_security_zh
title: "ShortP2P 与 TorgLink 的安全性"
kicker: "安全报告"
summary: "对 ShortP2P 协议在提交 58a7b41 上的静态代码审查：共 16 项发现，其中 5 项为高严重级别。ShortP2P 是 TorgLink 的即时通讯协议；这些发现也涉及 TorgLink/ShortP2P 组合。未发现远程代码执行级别的严重漏洞，但握手未认证发起方，X25519 未与 Ed25519 绑定，没有前向保密，而 ML-KEM 只作为标记接入。"
date: "2026-12-30"
date_display: "30.12.2026"
commit: "58a7b41"
commit_date: "27.11.2026"
findings: 16
high_count: 5
meta_title: "ShortP2P 与 TorgLink 的安全性 — TorgLink"
meta_description: "对 ShortP2P 协议在提交 58a7b41 上的静态代码审查：共 16 项发现，其中 5 项为高严重级别。ShortP2P 是 TorgLink 的即时通讯协议；这些发现也涉及 TorgLink/ShortP2P 组合。未发现远程代码执行级别的严重漏洞，但握手未认证发起方，X25519 未与 Ed25519 绑定，没有前向保密，而 ML-KEM 只作为标记接入。"
permalink: /torglink/zh/problems/shortp2p-security/
---
