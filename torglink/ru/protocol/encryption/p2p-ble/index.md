---
layout: docs
lang: ru
title: P2P over BLE
permalink: /torglink/ru/protocol/encryption/p2p-ble/
doc_kind: encryption
---
# 4. P2P over BLE

Same logical crypto packets as UDP (Schemes 1-2) over Bluetooth transport.
Identity advertisements and invite RSA public JSON stay clear.

![P2P over BLE](/assets/img/docs/encryption/04-p2p-ble.svg)

### Diagram text

```text
VECTOR TEXT: 04-p2p-ble.svg
[App] -> [Sch.1+2 identical packets] -> [BLE] -> [Peer decrypt]
crypto unchanged vs UDP; transport only differs
```

