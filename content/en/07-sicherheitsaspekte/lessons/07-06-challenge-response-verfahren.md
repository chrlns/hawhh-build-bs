---
title: Challenge-Response Procedures
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
---
### Challenge-Response Procedures

In challenge-response procedures, the server sends a challenge to the client, who must respond to it with a corresponding response.

A simple example of such a procedure could look as follows:

1. The client chooses a secret algorithm, e.g. $f(x) = x^2$.
2. At login, the server chooses a random number, e.g. $x = 7$, and computes $f(7) = 7^2 = 49$.
3. The server sends the challenge $y_1 = 7$ to the client.
4. The client, who knows the algorithm, also computes $f(7) = 7^2 = 49$.
5. The client sends the response $y_2 = 49$ to the server.
6. The server compares the response $y_2$ with the expected value $f(7) = 49$ precomputed in step 2 and grants access in case of a match.

In practice, of course, more complex functions are used, often cryptographic hash functions that can vary depending on the time of day or other factors. This procedure has the advantage that the actual secret (the algorithm) is never transmitted over the network.

### Authentication by Possession

In authentication by possession, access is granted if the user is in physical possession of a specific device or token. A typical example of this is smart cards.

Smart cards contain an integrated microchip that can perform cryptographic operations. During authentication, the system communicates with the smart card, similar to the challenge-response procedure. The advantage lies in the fact that the private key never leaves the smart card, which increases security.

Implementations of this concept also include hardware security keys or the use of smartphones as authentication devices.

### Biometric Authentication

Biometric authentication uses unique physical characteristics or behaviors to identify users. Common biometric characteristics include:

- Fingerprints
- Face recognition
- Iris patterns
- Voice profiles
- Hand geometry
- Gait analysis

Biometric procedures offer the advantage that they cannot be forgotten or lost like passwords or tokens. However, they also bring their own challenges, such as the need for special hardware to capture the characteristics and ethical concerns regarding the storage and processing of biometric data.

Another important aspect is the immutability of biometric characteristics: while a compromised password can simply be changed, this is not possible with a fingerprint. Therefore, biometric systems must be protected particularly carefully against forgery and replay attacks.

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::