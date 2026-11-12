---
layout: docs
lang: es
title: P2P over mesh (LoRa / Meshtastic)
permalink: /torglink/es/protocol/encryption/p2p-mesh/
doc_kind: encryption
---
# 5. P2P over mesh (LoRa / Meshtastic)

Application crypto remains Schemes 1-2; host mesh framing is outside ShortP2P.Crypto.
Smaller MTU may increase ChunkCodec fragmentation.

![P2P over mesh (LoRa / Meshtastic)](/assets/img/docs/encryption/05-p2p-mesh.svg)

### Diagram text

```text
VECTOR TEXT: 05-p2p-mesh.svg
[App] -> [Chunk+Sch.2] -> [mesh TX] -> [hops] -> [mesh RX] -> [Sch.2 decrypt] -> [App]
```

