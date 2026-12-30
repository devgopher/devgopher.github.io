---
layout: problem
lang: de
section: problems
problem: true
report: shortp2p_security_de
title: "Sicherheit von ShortP2P und TorgLink"
kicker: "Sicherheitsbericht"
summary: "Statische Code-Überprüfung des ShortP2P-Protokolls auf dem Commit 58a7b41: 16 Befunde, davon 5 mit hohem Schweregrad. ShortP2P ist das Messenger-Protokoll von TorgLink; die Befunde betreffen auch das Zusammenspiel TorgLink/ShortP2P. Kritische Schwachstellen auf dem Niveau von Remote-Code-Execution wurden nicht gefunden, doch der Handshake authentifiziert den Initiator nicht, X25519 ist nicht an Ed25519 gebunden, es gibt keine Forward Secrecy, und ML-KEM ist nur als Label angebunden."
date: "2026-12-30"
date_display: "30.12.2026"
commit: "58a7b41"
commit_date: "27.11.2026"
findings: 16
high_count: 5
meta_title: "Sicherheit von ShortP2P und TorgLink — TorgLink"
meta_description: "Statische Code-Überprüfung des ShortP2P-Protokolls auf dem Commit 58a7b41: 16 Befunde, davon 5 mit hohem Schweregrad. ShortP2P ist das Messenger-Protokoll von TorgLink; die Befunde betreffen auch das Zusammenspiel TorgLink/ShortP2P. Kritische Schwachstellen auf dem Niveau von Remote-Code-Execution wurden nicht gefunden, doch der Handshake authentifiziert den Initiator nicht, X25519 ist nicht an Ed25519 gebunden, es gibt keine Forward Secrecy, und ML-KEM ist nur als Label angebunden."
permalink: /torglink/de/problems/shortp2p-security/
---
