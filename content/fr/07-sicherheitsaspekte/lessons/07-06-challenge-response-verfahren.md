---
title: Procédés Challenge-Response
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
machine_translated: true
---
### Procédés Challenge-Response

Avec les procédés Challenge-Response, le serveur envoie un défi (Challenge) au client, qui doit y répondre avec une réponse appropriée (Response).

Un exemple simple d'un tel procédé pourrait ressembler à ce qui suit :

1. Le client choisit un algorithme secret, par ex. $f(x) = x^2$.
2. Lors de la connexion, le serveur choisit un nombre aléatoire, par ex. $x = 7$, et calcule $f(7) = 7^2 = 49$.
3. Le serveur envoie le challenge $y_1 = 7$ au client.
4. Le client, qui connaît l'algorithme, calcule également $f(7) = 7^2 = 49$.
5. Le client envoie la response $y_2 = 49$ au serveur.
6. Le serveur compare la response $y_2$ à la valeur attendue précalculée à l'étape 2, $f(7) = 49$, et accorde l'accès en cas de correspondance.

En pratique, on utilise bien sûr des fonctions plus complexes, souvent des fonctions de hachage cryptographiques, qui peuvent varier selon le moment de la journée ou d'autres facteurs. Ce procédé offre l'avantage que le véritable secret (l'algorithme) n'est jamais transmis via le réseau.

### Authentification par possession

Avec l'authentification par possession, l'accès est accordé si l'utilisateur est en possession physique d'un appareil ou d'un jeton déterminé. Un exemple typique pour cela sont les smartcards.

Les smartcards contiennent une puce intégrée, qui peut effectuer des opérations cryptographiques. Lors de l'authentification, le système communique avec la smartcard, de manière similaire au procédé Challenge-Response. L'avantage réside dans le fait que la clé privée ne quitte jamais la smartcard, ce qui augmente la sécurité.

Les implémentations de ce concept comprennent aussi des clés de sécurité matérielles ou l'utilisation de smartphones comme appareils d'authentification.

### Authentification biométrique

L'authentification biométrique utilise des caractéristiques physiques ou des comportements uniques pour l'identification des utilisateurs. Parmi les caractéristiques biométriques courantes, on trouve :

- Empreintes digitales
- Reconnaissance faciale
- Motifs de l'iris
- Profils vocaux
- Géométrie de la main
- Analyse de la marche

Les procédés biométriques offrent l'avantage de ne pas pouvoir être oubliés ou perdus comme des mots de passe ou des jetons. Cependant, ils comportent aussi leurs propres défis, comme la nécessité d'un matériel spécial pour la saisie des caractéristiques et des considérations éthiques concernant le stockage et le traitement des données biométriques.

Un autre aspect important est l'immuabilité des caractéristiques biométriques : alors qu'un mot de passe compromis peut simplement être changé, cela n'est pas possible pour une empreinte digitale. Par conséquent, les systèmes biométriques doivent être protégés contre les falsifications et les attaques par rejeu (Replay-Angriffe) avec un soin particulier.

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::
