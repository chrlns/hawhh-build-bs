---
title: Menaces et bases de la sécurité des systèmes d'exploitation
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
machine_translated: true
---
## Aperçu

Dans un monde en réseau et en voie de numérisation, les aspects de sécurité des systèmes d'exploitation occupent une place centrale. Ils forment le fondement de la protection des données, de l'intégrité des systèmes et de la disponibilité des services. Ce chapitre est consacré à la thématique de la sécurité des systèmes d'exploitation.

Nous commencerons par un aperçu du paysage des menaces et de la motivation des différents types d'assaillants. Cette réflexion nous conduit à la question fondamentale de savoir s'il est possible de construire des systèmes entièrement sûrs. Dans ce contexte, le concept de Trusted Computing Base est introduit.

Un point fort du chapitre porte sur les mécanismes de contrôle d'accès et de gestion des ressources. Nous examinons les concepts des domaines de protection, des listes de contrôle d'accès et des Capabilities, qui permettent aux systèmes d'exploitation de contrôler et de surveiller avec précision l'accès aux ressources critiques.

L'authentification des utilisateurs représente une autre composante de la sécurité des systèmes. Nous analysons différentes méthodes d'authentification, des méthodes classiques par mot de passe aux techniques comme les mots de passe à usage unique et les procédés Challenge-Response, jusqu'aux approches biométriques et aux standards modernes comme WebAuthn.

Enfin, nous nous attacherons à l'étude de vulnérabilités et de techniques d'attaque spécifiques. Nous considérons les attaques par débordement de tampon, les attaques de réutilisation de code et des méthodes plus subtils comme les attaques par chaîne de formatage. Nous discutons aussi de contre-mesures comme la protection contre l'exécution de données et l'Address Space Layout Randomization, que les systèmes d'exploitation modernes implémentent pour rendre ce type d'attaques plus difficile.

La sécurité des systèmes d'exploitation revêt une grande importance pour l'intégrité et la fiabilité des systèmes informatiques modernes. Les systèmes d'exploitation forment la base de toutes les applications et des services construits dessus, de sorte que leur sécurité joue un rôle central pour la sécurité globale d'un système. La motivation de s'occuper intensivement de la sécurité des systèmes d'exploitation résulte des menaces multiples auxquelles les systèmes informatiques sont exposés.

Ces menaces peuvent être classées en trois catégories principales, qui correspondent directement aux objectifs de protection fondamentaux de la sécurité informatique : confidentialité, intégrité et disponibilité. Le risque de divulgation de données confidentielles menace la confidentialité, tandis que la possibilité de manipulation de données met en péril l'intégrité. Les attaques visant un refus de service (Denial of Service) menacent la disponibilité des systèmes et des services.

Pour faire face efficacement à ces menaces, il est essentiel d'implémenter des mécanismes de protection robustes dans les systèmes d'exploitation. Ces mécanismes doivent être capables de contrôler avec précision l'accès aux ressources et de garantir une authentification fiable des utilisateurs. En outre, il est très important d'éviter les erreurs logicielles typiques, qui peuvent conduire à des vulnérabilités et des failles dans les logiciels proches du système.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::
