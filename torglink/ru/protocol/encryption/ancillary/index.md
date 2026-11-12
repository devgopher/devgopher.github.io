---
layout: docs
lang: ru
title: Ancillary crypto (non-chat wire)
permalink: /torglink/ru/protocol/encryption/ancillary/
doc_kind: encryption
---
# 12. Ancillary crypto (non-chat wire)

SafetyNumber, profile .tlp backup (PBKDF2 + ChaCha20-Poly1305), RSA-1024 identity.

![Ancillary crypto (non-chat wire)](/assets/img/docs/encryption/12-ancillary.svg)

### Diagram text

```text
VECTOR TEXT: 12-ancillary.svg
[SafetyNumber SHA-256] | [Profile backup PBKDF2 + ChaCha20-Poly1305] | [RSA-1024 identity]
```

