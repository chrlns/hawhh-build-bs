---
title: WebAuthn and Passkeys
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
---
### WebAuthn and Passkeys

WebAuthn (Web Authentication) is a modern standard for authentication on the web, developed by the FIDO Alliance and the World Wide Web Consortium (W3C). It enables secure, passwordless sign-in through strong multi-factor authentication.

The concept of passkeys is built on WebAuthn and represents a user-friendly implementation. Passkeys work according to the principle of public-key cryptography:

1. During registration, the authenticator (e.g. a smartphone or a dedicated security key) generates a key pair.
2. The public key is sent to the service and linked to the user account.
3. The private key remains securely stored on the user's device.
4. At sign-in, the service requests a signature created with the private key and verified with the public key.

The advantages of WebAuthn and passkeys are numerous:

- Increased security: protection against phishing, password theft, and password reuse
- Improved usability: simpler and faster sign-in without the need to remember complex passwords
- Data privacy: minimisation of the risk of data leaks, since no sensitive credentials are stored on servers

The implementation of WebAuthn and passkeys represents a comparatively more secure and user-friendly form of authentication. It combines the advantages of authentication by possession (the user's device) with biometric methods or PINs for local unlocking, which enables robust multi-factor authentication.

In summary, modern operating systems and applications increasingly rely on a combination of various authentication mechanisms in order to achieve an optimal balance between security and usability. The choice of the appropriate method depends on the specific requirements of the system, the security needs, and the usage context.

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::