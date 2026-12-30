---
layout: problem
lang: ru
section: problems
problem: true
report: shortp2p_security_ru
title: "Безопасность ShortP2P и TorgLink"
kicker: "Отчёт по безопасности"
summary: "Статический обзор кода протокола ShortP2P на коммите 58a7b41: 16 находок, из них 5 высокой серьёзности. ShortP2P — протокол мессенджера TorgLink; находки относятся и к связке TorgLink/ShortP2P. Критических уязвимостей уровня удалённого выполнения кода не найдено, но handshake не аутентифицирует инициатора, X25519 не связан с Ed25519, нет forward secrecy, а ML-KEM подключён только как метка."
date: 2026-12-30
date_display: "30.12.2026"
commit: "58a7b41"
commit_date: "27.11.2026"
findings: 16
high_count: 5
meta_title: "Безопасность ShortP2P и TorgLink — TorgLink"
meta_description: "Статический обзор кода протокола ShortP2P на коммите 58a7b41: 16 находок, включая отсутствие аутентификации handshake, отсутствие forward secrecy, DoS через чанки и дефолтные секреты сервера. ShortP2P — протокол мессенджера TorgLink."
permalink: /torglink/ru/problems/shortp2p-security/
---
