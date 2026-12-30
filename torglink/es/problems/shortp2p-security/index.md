---
layout: problem
lang: es
section: problems
problem: true
report: shortp2p_security_es
title: "Seguridad de ShortP2P y TorgLink"
kicker: "Informe de seguridad"
summary: "Revisión estática del código del protocolo ShortP2P en el commit 58a7b41: 16 hallazgos, de los cuales 5 son de gravedad alta. ShortP2P es el protocolo de mensajería de TorgLink; los hallazgos afectan también al conjunto TorgLink/ShortP2P. No se encontraron vulnerabilidades críticas de ejecución remota de código, pero el handshake no autentica al iniciador, X25519 no está vinculado a Ed25519, no hay forward secrecy y ML-KEM solo está conectado como etiqueta."
date: "2026-12-30"
date_display: "30.12.2026"
commit: "58a7b41"
commit_date: "27.11.2026"
findings: 16
high_count: 5
meta_title: "Seguridad de ShortP2P y TorgLink — TorgLink"
meta_description: "Revisión estática del código del protocolo ShortP2P en el commit 58a7b41: 16 hallazgos, de los cuales 5 son de gravedad alta. ShortP2P es el protocolo de mensajería de TorgLink; los hallazgos afectan también al conjunto TorgLink/ShortP2P. No se encontraron vulnerabilidades críticas de ejecución remota de código, pero el handshake no autentica al iniciador, X25519 no está vinculado a Ed25519, no hay forward secrecy y ML-KEM solo está conectado como etiqueta."
permalink: /torglink/es/problems/shortp2p-security/
---
