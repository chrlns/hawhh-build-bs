---
title: Principes du matériel d'entrées/sorties
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
machine_translated: true
---
## Aperçu

Les opérations d'entrée et de sortie constituent l'interface entre le monde abstrait des applications logicielles et la réalité physique des composants matériels. Ce chapitre est consacré à l'interaction complexe entre le système d'exploitation, les logiciels d'application et les multiples périphériques d'entrée et de sortie d'un système informatique.

Nous commencerons par examiner le matériel d'E/S fondamental. Nous y distinguerons les périphériques orientés bloc et les périphériques orientés caractère, et nous étudierons le rôle des contrôleurs en tant qu'intermédiaires entre le système d'exploitation et les périphériques. Une attention particulière sera accordée aux différentes techniques d'accès, y compris l'accès basé sur les ports, le Memory-Mapped I/O et le Direct Memory Access (DMA).

Nous nous tournerons ensuite vers les aspects logiciels de la gestion des entrées et sorties. Nous analyserons les objectifs et l'architecture en couches du logiciel d'E/S et nous examinerons différentes stratégies d'implémentation, telles que l'E/S programmée et l'E/S pilotée par interruption. Le rôle central des pilotes de périphériques et le concept d'E/S UNIX seront également discutés en détail.

Ensuite, nous jetterons un regard sur quelques composants matériels d'une importance particulière pour les entrées et sorties. Il s'agit notamment des mémoires de masse fixes, aussi bien sous forme de disques durs mécaniques que de lectures à l'état solide modernes, ainsi que des horloges et des timers, indispensables au pilotage temporel du système d'exploitation. Dans le domaine des périphériques de sortie, nous examinerons aussi bien la sortie traditionnelle en mode texte que les interfaces graphiques modernes et l'architecture complexe des cartes graphiques modernes.

Enfin, nous nous pencherons sur les défis de l'ordonnancement E/S et sur les stratégies d'optimisation que les systèmes d'exploitation modernes utilisent pour garantir une utilisation efficace et équitable des ressources d'entrée et de sortie.

L'entrée/sortie (E/S) est un élément fondamental de tout système informatique et permet l'interaction entre l'ordinateur et son environnement. Le système d'exploitation y joue un rôle central de gestionnaire du matériel, en l'initialisant, en contrôlant les accès et en assurant une répartition sûre et équitable des ressources.

### Périphériques d'entrée et de sortie

Du point de vue de la programmation, les périphériques d'entrée et de sortie peuvent être répartis en différentes classes. Les périphériques d'entrée comprennent, par exemple, des périphériques tels que les claviers, les souris et les capteurs, tandis que les écrans, les imprimantes et les bras robotisés représentent des périphériques de sortie typiques (bon, les bras robotisés ne sont peut-être pas encore si typiques). Les dispositifs de stockage tels que les disques durs ou les DVD peuvent être utilisés à la fois pour l'entrée et pour la sortie. Une classification grossière distingue les périphériques orientés bloc (Block Devices) et les périphériques orientés caractère (Character Devices), bien qu'il existe aussi des appareils qui ne peuvent pas être attribués de manière univoque.

:::quiz{src="06-01-io-hardware.quiz.json"}:::
