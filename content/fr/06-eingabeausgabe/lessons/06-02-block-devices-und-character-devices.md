---
title: Block Devices et Character Devices
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
machine_translated: true
---
### Block Devices et Character Devices

*Les Block Devices* transmettent toujours les données par blocs, typiquement en tailles de 512 à 32768 octets. Une caractéristique essentielle est l'accès aléatoire à ces blocs de données, car chaque bloc est adressable directement. Les disques durs et les SSD sont des exemples classiques de Block Devices.

*Les Character Devices*, en revanche, envoient ou reçoivent un flux continu de caractères, qui ne sont pas adressables individuellement. Les représentants typiques sont les souris, les claviers et les appareils réseau. L'accès à un Character Device, par exemple la lecture depuis un socket, se fait caractère par caractère, bien que des tampons (buffers) soient bien sûr utilisés à de nombreux endroits (et peuvent l'être), ce qui nous permet aussi de traiter les données par blocs. Cependant, ces blocs ne sont pas adressables et nous ne recevons toujours que le bloc suivant.

Il est important de noter que cette classification n'est pas toujours univoque. Certains appareils, comme les clés USB, peuvent fonctionner à la fois comme Block Device et comme Character Device selon le contexte.

### Contrôleurs et leur mode de fonctionnement

Les contrôleurs sont des composants essentiels de l'architecture E/S, qui agissent comme intermédiaires entre le processeur principal et les périphériques d'entrée/sortie. Ils peuvent être intégrés à la carte mère, réalisés sous forme de carte d'extension séparée ou implémentés directement dans l'appareil lui-même. Leurs tâches principales comprennent le pilotage et la surveillance des appareils connectés.

Un contrôleur typique dispose d'au moins deux interfaces : une pour la communication avec le processeur ou la mémoire principale, et une pour le pilotage de l'appareil spécifique. De plus, les contrôleurs possèdent généralement une mémoire interne (tampon) et des registres spéciaux pour le pilotage et la surveillance de l'état.

La communication entre le système d'exploitation et les contrôleurs s'effectue via différents mécanismes, qui seront expliqués plus en détail dans la section suivante.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::
