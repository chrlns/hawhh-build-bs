---
title: Estructuras del sistema operativo
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
machine_translated: true
---
La estructura de un sistema operativo determina de forma decisiva su rendimiento, flexibilidad, seguridad y mantenibilidad. A lo largo del desarrollo de los sistemas operativos se fueron consolidando diversos enfoques, cada uno con ventajas e inconvenientes específicos. En este apartado examinaremos las estructuras de sistema operativo más importantes y compararemos sus características.

### Sistemas monolíticos

Los sistemas monolíticos representan el enfoque tradicional de la arquitectura de sistemas operativos. En esta estructura, todo el sistema operativo se ejecuta como «un programa» en modo kernel. Todas las funciones del sistema operativo están estrechamente entretejidas y comparten un espacio de direcciones común. Esto conduce a una comunicación muy eficiente entre las distintas partes del sistema, ya que las llamadas a funciones pueden realizarse de forma directa y sin sobrecarga. Técnicamente, todas las partes del núcleo están enlazadas en un solo programa.

Las primeras versiones de Unix y el núcleo de Linux (aunque el núcleo de Linux moderno puede considerarse un núcleo híbrido) son ejemplos de sistemas monolíticos. La principal ventaja de esta estructura reside en su rendimiento, ya que el acceso directo a los recursos de hardware y la estrecha integración de todos los componentes permiten una ejecución rápida.

Sin embargo, esta estructura también conlleva inconvenientes considerables. La complejidad y las diversas dependencias entre las funciones hacen que los sistemas monolíticos sean difíciles de mantener y de ampliar. Un error en una parte del sistema puede potencialmente provocar el bloqueo total del sistema, lo que prejudica la estabilidad y la fiabilidad.

:::quiz{src="01-09-strukturen.quiz.json"}:::