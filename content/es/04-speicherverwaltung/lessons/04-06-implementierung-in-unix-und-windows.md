---
title: Implementación en Unix y Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### Implementación en Unix y Windows

La implementación de la memoria virtual varía entre los distintos sistemas operativos; aquí, como ejemplo, las diferencias entre Unix y Windows, que siguen sendos enfoques distintos.

En sistemas basados en Unix:

- Uso de una estrategia de reemplazo global
- Empleo de un «page daemon», que revisa periódicamente el estado de la memoria y desplaza páginas a disco cuando es necesario
- Uso de un algoritmo del reloj (Clock) modificado para el reemplazo de páginas
- Implementación de un proceso «swapper», que carga y desplaza procesos completos para regular la presión de memoria

En Windows:

- Uso de una estrategia de reemplazo local basada en el modelo *working set*
- Cada proceso tiene un working set mínimo y uno máximo
- Empleo de un «balance set manager», que revisa periódicamente el estado del sistema
- Implementación de un «working set manager», que ajusta el tamaño de los working sets de los procesos
- Combinación de las estrategias de working set y de frecuencia de fallos de página (page fault frequency) para una asignación de memoria adaptativa

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::