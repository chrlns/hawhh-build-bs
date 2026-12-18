---
title: Translation Lookaside Buffer (TLB)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
machine_translated: true
---
#### Translation Lookaside Buffer (TLB)

El Translation Lookaside Buffer (TLB) es una caché especial en la Memory Management Unit (MMU) que guarda traducciones de direcciones virtuales a físicas usadas recientemente. El TLB acelera considerablemente el proceso de traducción de direcciones, ya que puede proporcionar traducciones de uso frecuente sin acceder a la tabla de páginas en la memoria principal.

El TLB funciona según el siguiente principio:

1. En una traducción de direcciones, primero se busca en el TLB.
2. En un acierto de TLB (hit), la dirección física se devuelve directamente.
3. En un fallo de TLB (miss), se consulta la tabla de páginas y se actualiza el TLB.

La eficiencia del TLB se basa en el principio de localidad, ya que los programas tienden a acceder a un número relativamente pequeño de páginas en intervalos cortos de tiempo.

:::image{src="../media/tlb-ablauf.svg" alt="Diagrama de flujo: dirección virtual, el acierto de TLB devuelve la dirección física directamente, en caso de fallo se consulta la tabla de páginas y se complementa el TLB" caption="Traducción con TLB en caso de acierto y de fallo"}:::

### Estrategias de paginación

#### Estrategias de reemplazo

Las estrategias de reemplazo determinan qué página debe eliminarse de la memoria principal cuando se necesita espacio para una nueva página. El objetivo es minimizar la tasa de fallos de página. Algunas estrategias importantes son:

- FIFO (First-In-First-Out): se reemplaza la página más antigua. Fácil de implementar, pero a menudo no óptimo.
- LRU (Least Recently Used): se reemplaza la página que lleva más tiempo sin usarse. Teóricamente muy efectivo, pero costoso de implementar.
- Algoritmo del reloj (Clock): una aproximación de LRU más sencilla de implementar. Utiliza un «bit de referencia» para cada página y simula una aguja de reloj que recorre las páginas.
- Random: selección aleatoria de la página a reemplazar. Sorprendentemente efectivo en la práctica y fácil de implementar.

La elección de la estrategia de reemplazo tiene una influencia considerable en el rendimiento del sistema y debe adaptarse con cuidado a los requisitos y a las características del sistema.

#### Estrategias de asignación de memoria

Las estrategias de asignación de memoria se ocupan de la cuestión de cuántos marcos de página deben asignarse a cada proceso. Este es un equilibrio entre maximizar la multiprogramación y minimizar la tasa de fallos de página. Los enfoques importantes son:

- Asignación fija: a cada proceso se le asigna un número fijo de marcos de página. Sencillo, pero poco flexible.
- Asignación proporcional: la asignación se basa en el tamaño del proceso. Más justa, pero posiblemente no óptima para las necesidades reales.
- Modelo de working set: se basa en la idea de que un proceso puede trabajar eficientemente si su «working set» (el conjunto de las páginas actualmente necesarias) está en la memoria principal. La asignación se adapta dinámicamente a las necesidades del proceso.
- Page Fault Frequency (PFF): adapta la asignación basándose en la tasa de fallos de página del proceso. Si la tasa es demasiado alta, se asignan más marcos de página; si es demasiado baja, se le retiran marcos de página.

Estas estrategias buscan encontrar un equilibrio óptimo entre los recursos del sistema y las necesidades de los procesos, para maximizar el rendimiento global del sistema.

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::