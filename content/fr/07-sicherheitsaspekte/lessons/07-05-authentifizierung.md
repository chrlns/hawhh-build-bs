---
title: Mécanismes d'authentification
chapter: 07-sicherheitsaspekte
lesson: 07-05-authentifizierung
order: 5
machine_translated: true
---
L'authentification des utilisateurs garantit que seules des personnes autorisées obtiennent un accès aux systèmes et aux ressources. Dans cette section, différents mécanismes d'authentification présentés sont introduits, qui reposent sur des principes différents : quelque chose que l'utilisateur sait, possède ou est.

:::image{src="../media/authentifizierung-faktoren.svg" alt="Trois catégories de l'authentification : ce que l'on sait (mot de passe, PIN), ce que l'on possède (carte à puce, jeton, smartphone), ce que l'on est (biométrique)" caption="Les trois catégories d'authentification et les procédés typiques"}:::

### Protection par mot de passe

La protection par mot de passe est toujours l'une des méthodes d'authentification les plus répandues. Les utilisateurs s'identifient ici en saisissant un nom d'utilisateur et un mot de passe correspondant. Malgré sa simplicité et sa diffusion, cette approche présente quelques faiblesses inhérentes.

Un problème principal de la protection par mot de passe réside dans la tendance humaine à choisir des mots de passe faibles ou faciles à deviner. De plus, les utilisateurs ont tendance à réutiliser des mots de passe sur plusieurs systèmes, ce qui compromet encore davantage la sécurité. L'oubli des utilisateurs constitue un autre défi, qui conduit souvent à des pratiques non sûres comme l'annotation des mots de passe.

Pour faire face à ces problèmes, les systèmes modernes s'appuient souvent sur des politiques de mots de passe, qui fixent des exigences minimales quant à la complexité et à la longueur des mots de passe. En plus, des mécanismes comme l'authentification à deux facteurs sont implémentés pour augmenter la sécurité.

### Mots de passe à usage unique (One-Time-Passwords)

Les mots de passe à usage unique (OTP) représentent une amélioration par rapport aux mots de passe statiques, en utilisant un nouveau mot de passe unique pour chaque authentification. Une approche classique pour cela est la méthode de Lamport, qui repose sur une chaîne de hachage à sens unique.

Avec la méthode de Lamport, on choisit d'abord un mot de passe secret « s » et on fixe un nombre $n$ de mots de passe à usage unique souhaités. Les mots de passe à usage unique sont alors générés par l'application répétée d'une fonction de hachage cryptographique $f$ :

- $P_n = f(f(f(f(s))))$
- $P_{n-1} = f(f(f(s)))$
- $P_{n-2} = f(f(s))$
- ...

À chaque authentification, le mot de passe suivant de la chaîne est utilisé, puis jeté. Ce procédé offre une sécurité supérieure aux mots de passe statiques, car même en cas d'interception d'un mot de passe, aucune déduction sur les mots de passe futurs n'est possible.

Regardons le procédé avec un exemple simple : au lieu d'un mot de passe textuel, nous utilisons simplement des nombres et notre fonction de hachage est très simple (et définitivement pas cryptographiquement sûre). Nous choisissons $f(x) = (3 x^2 + 5) \mod 11$ et voulons générer trois mots de passe ($n=3$). Comme mot de passe de départ secret, nous prenons le nombre $13$.

Nous calculons donc trois mots de passe à usage unique :

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Pour l'authentification, on utilise maintenant le mot de passe portant le plus grand numéro. Dès qu'il a été utilisé avec succès, il est jeté. Un assaillant n'est pas aidé par l'interception du mot de passe, car il devrait pour cela casser la fonction de hachage (cryptographique). (Dans notre exemple, ce serait trivial.)

:::quiz{src="07-05-authentifizierung.quiz.json"}:::
