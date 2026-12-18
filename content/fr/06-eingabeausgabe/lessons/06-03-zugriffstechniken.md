---
title: Techniques d'accès
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
machine_translated: true
---
### Techniques d'accès

Différentes techniques existent pour accéder aux périphériques E/S et à leurs contrôleurs ; elles se distinguent par leur efficacité et leur complexité. Les trois méthodes principales sont l'accès basé sur les ports, le Memory-Mapped I/O et le Direct Memory Access (DMA).

#### Accès basé sur les ports

Lors de l'accès basé sur les ports, également connu sous le nom de Programmed I/O, le CPU utilise des instructions spéciales pour accéder aux registres du contrôleur. Cette méthode utilise un espace d'adresses E/S séparé, distinct de l'espace d'adresses de la mémoire principale. Les instructions typiques sont `in` pour lire et `out` pour écrire des données.

Un exemple en assembleur x86 pourrait ressembler à ceci :

```
mov ecx, 4
loop: jz end
  in eax, 0x10  # Lese 32 Bit von Port 16 (0x10)
  mov [ebx], eax
  add ebx, 1
  sub ecx, 1
  jmp loop
end:
```

Ce code lit 12 octets (4 x 32 bits) à partir d'un port E/S. L'accès basé sur les ports est relativement simple à implémenter, mais nécessite beaucoup de travail de la part du CPU.

#### Memory-Mapped I/O

Avec le Memory-Mapped I/O, les registres et la mémoire du contrôleur sont mappés dans l'espace d'adresses de la mémoire virtuelle. Cela permet d'accéder aux périphériques E/S avec les mêmes instructions que celles utilisées pour les accès mémoire normaux. L'avantage réside dans le traitement unifié des opérations mémoire et E/S, ce qui simplifie la programmation et améliore potentiellement les performances.
C'est tout particulièrement le cas pour les appareils qui disposent de leurs propres zones de mémoire, par ex. les cartes graphiques avec leur mémoire vidéo, qui sont adressées par MMIO.

#### Direct Memory Access (DMA)

DMA est une technique avancée qui permet de transférer de grandes quantités de données directement entre les périphériques E/S et la mémoire principale, sans solliciter le CPU pour chaque transfert de données. Avec cette méthode, le système d'exploitation transmet au contrôleur DMA l'adresse de départ et la taille de la zone de mémoire principale concernée. Le contrôleur DMA pilote ensuite de manière autonome le transfert de données entre le contrôleur de périphérique et la mémoire principale.

Une fois l'opération terminée, le contrôleur DMA informe le système d'exploitation de la fin du transfert au moyen d'une interruption. DMA est particulièrement efficace pour le transfert de grandes quantités de données, car il décharge le CPU et permet un traitement parallèle.

Le choix de la technique d'accès appropriée dépend de différents facteurs, tels que le type d'appareil, la vitesse de transmission requise et l'architecture du système. Les systèmes d'exploitation modernes implémentent souvent une combinaison de ces techniques afin d'optimiser l'efficacité des opérations E/S et d'utiliser au mieux les ressources du système.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::
