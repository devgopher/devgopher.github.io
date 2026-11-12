---
layout: docs
lang: es
title: P2P session establishment (RSA to session keys)
permalink: /torglink/es/protocol/encryption/p2p-session/
doc_kind: encryption
---
# 1. P2P session establishment (RSA to session keys)

Applies to mesh / UDP / BLE before ciphertext messages.
Roles: smaller CompressedNetworkId (12 B) = leader; larger = follower.
Session material: aesKey[16] || macKey[32] (RNG), wrapped with RSA-OAEP(SHA-1).
Wire: leader 0x01||CT(128); follower may send 0x04||NetworkId(12).
Sources: P2PHandshake.cs, P2PCrypto.cs, ChatP2pSession / HandshakeTransceiver.

![P2P session establishment (RSA to session keys)](/assets/img/docs/encryption/01-p2p-session.svg)

### Diagram text

```text
VECTOR TEXT: 01-p2p-session.svg
[RNG 48B aes||mac] -> [RSA-OAEP-SHA1 peer pub] -> [wire 0x01||CT128]
                                                      |
peer: [0x01] -> [RSA-OAEP-SHA1 local priv] -> [P2PSession AES+HMAC]
follower may send [0x04||NetworkId12] first (plaintext wrapper)
```

