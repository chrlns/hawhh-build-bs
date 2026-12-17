---
title: Mécanismes de synchronisation POSIX
chapter: 03-synchronisation
lesson: 03-13-posix-synchronisation
order: 13
machine_translated: true
---
### Signaux

Les signaux sont un mécanisme des systèmes UNIX pour la communication inter-processus et le contrôle des processus. Ils permettent d'informer les processus d'événements survenus et d'y réagir. Les principales caractéristiques des signaux dans UNIX sont :

- Les signaux sont des interruptions logicielles qui peuvent être envoyées de manière asynchrone aux processus.
- Ils peuvent être envoyés d'un processus à un autre ou émis en interne par le noyau du système d'exploitation.
- Les processus peuvent définir des gestionnaires de signaux pour réagir à des signaux spécifiques.
- L'envoi et la réception de signaux sont gérés par le noyau du système d'exploitation.

Un aspect important des signaux est que les signaux survenant simultanément sont présentés au processus sans ordre prévisible. Cela peut conduire à des difficultés en programmation, en particulier lorsque l'ordre du traitement des signaux est critique.

Les signaux sont souvent utilisés à des fins diverses, telles que :

- Le contrôle des processus (p. ex. SIGKILL pour terminer un processus)
- Le traitement des erreurs (p. ex. SIGSEGV en cas d'erreurs d'accès à la mémoire)
- La communication entre processus
- Les événements temporisés (p. ex. SIGALRM pour les minuteurs)

L'utilisation des signaux exige une programmation soigneuse, car ils peuvent conduire à des race conditions et à d'autres problèmes difficiles à déboguer.

:::quiz{src="03-13-posix-synchronisation.quiz.json"}:::
