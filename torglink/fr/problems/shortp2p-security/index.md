---
layout: problem
lang: fr
section: problems
problem: true
report: shortp2p_security_fr
title: "Sécurité de ShortP2P et TorgLink"
kicker: "Rapport de sécurité"
summary: "Analyse statique du code du protocole ShortP2P au commit 58a7b41 : 16 constats, dont 5 de gravité élevée. ShortP2P est le protocole de messagerie de TorgLink ; les constats concernent aussi l'ensemble TorgLink/ShortP2P. Aucune vulnérabilité critique de type exécution de code à distance n'a été trouvée, mais la poignée de main n'authentifie pas l'initiateur, X25519 n'est pas lié à Ed25519, il n'y a pas de forward secrecy et ML-KEM n'est intégré que comme étiquette."
date: "2026-12-30"
date_display: "30.12.2026"
commit: "58a7b41"
commit_date: "27.11.2026"
findings: 16
high_count: 5
meta_title: "Sécurité de ShortP2P et TorgLink — TorgLink"
meta_description: "Analyse statique du code du protocole ShortP2P au commit 58a7b41 : 16 constats, dont 5 de gravité élevée. ShortP2P est le protocole de messagerie de TorgLink ; les constats concernent aussi l'ensemble TorgLink/ShortP2P. Aucune vulnérabilité critique de type exécution de code à distance n'a été trouvée, mais la poignée de main n'authentifie pas l'initiateur, X25519 n'est pas lié à Ed25519, il n'y a pas de forward secrecy et ML-KEM n'est intégré que comme étiquette."
permalink: /torglink/fr/problems/shortp2p-security/
---
