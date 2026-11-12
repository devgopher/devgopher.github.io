---
layout: docs
lang: zh
title: P2P over UDP (data / invite / relay)
permalink: /torglink/zh/protocol/encryption/p2p-udp/
doc_kind: encryption
---
# 3. P2P over UDP (data / invite / relay)

Ports: 17500 data, 17502 invite, 17501 presence, 17890 discovery.
Encrypted chat uses Schemes 1-2 on 17500; RELAY 0x22 may carry opaque 0x02.
Invite/presence/gossip remain plaintext.

![P2P over UDP (data / invite / relay)](/assets/img/docs/encryption/03-p2p-udp.svg)

### Diagram text

```text
VECTOR TEXT: 03-p2p-udp.svg
[App] -> [Sch.1+2 frames] -> [UDP 17500] -> [Peer]
optional path: [RELAY 0x22] carries opaque inner 0x02
plaintext: invite/presence/discovery
```

