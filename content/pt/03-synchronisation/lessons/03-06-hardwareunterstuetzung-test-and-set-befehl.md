---
title: Suporte de hardware: instrução test-and-set
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### Suporte de hardware: instrução test-and-set

Para melhorar a eficiência da espera ativa e permitir operações atômicas, os processadores modernos oferecem instruções especiais de hardware, como a instrução «test-and-set». Essa instrução permite verificar e ajustar uma variável em um único passo ininterruptível.

A instrução «test-and-set» pode ser representada em pseudocódigo da seguinte forma (ou seja, o hardware implementa isso de forma aproximadamente assim):

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

Com a ajuda dessa instrução, pode-se implementar um mecanismo de bloqueio simples:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Essa implementação garante que apenas um processo de cada vez possa entrar na seção crítica.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::