---
title: WebAuthn et Passkeys
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
machine_translated: true
---
### WebAuthn et Passkeys

WebAuthn (Web Authentication) est un standard moderne pour l'authentification sur le Web, développé par la FIDO Alliance et le World Wide Web Consortium (W3C). Il permet des connexions sûres, sans mot de passe, grâce à une authentification multi-facteur forte.

Le concept des Passkeys repose sur WebAuthn et représente une implémentation conviviale. Les Passkeys fonctionnent selon le principe de la cryptographie à clé publique :

1. Lors de l'enregistrement, l'authentificateur (par ex. un smartphone ou une clé de sécurité spéciale) génère une paire de clés.
2. La clé publique est envoyée au service et associée au compte utilisateur.
3. La clé privée reste stockée en sécurité sur l'appareil de l'utilisateur.
4. Lors de la connexion, le service demande une signature, créée avec la clé privée et vérifiée avec la clé publique.

Les avantages de WebAuthn et des Passkeys sont multiples :

- Sécurité accrue : protection contre le phishing, le vol de mots de passe et la réutilisation de mots de passe
- Convivialité améliorée : connexion plus simple et plus rapide, sans la nécessité de mémoriser des mots de passe complexes
- Protection des données : minimisation du risque de fuites de données, car aucune information de connexion sensible n'est stockée sur des serveurs

L'implémentation de WebAuthn et des Passkeys représente une authentification comparativement plus sûre et plus conviviale. Elle combine les avantages de l'authentification par possession (l'appareil de l'utilisateur) avec des méthodes biométriques ou des PIN pour le déverrouillage local, ce qui permet une authentification multi-facteur robuste.

En résumé, on peut dire que les systèmes d'exploitation et les applications modernes s'appuient de plus en plus sur une combinaison de différents mécanismes d'authentification pour atteindre un équilibre optimal entre sécurité et convivialité. Le choix de la méthode appropriée dépend des exigences spécifiques du système, du besoin de sécurité et du contexte d'utilisation.

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::
