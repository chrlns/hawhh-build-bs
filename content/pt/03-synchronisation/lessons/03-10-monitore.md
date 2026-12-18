---
title: Monitores
chapter: 03-synchronisation
lesson: 03-10-monitore
order: 10
machine_translated: true
---
Os monitores são um conceito de sincronização introduzido de forma independente por Per Brinch Hansen (1973) e C.A.R. Hoare (1974). Um monitor encapsula dados compartilhados e as operações que acessam esses dados em um módulo. O conceito básico de um monitor é que, em cada instante de tempo, apenas um thread pode estar ativo dentro do monitor, com o que a exclusão mútua é garantida automaticamente.

As principais vantagens dos monitores são:

- Simplificação da programação de sincronização pelo encapsulamento da lógica de sincronização
- Garantia automática da exclusão mútua
- Maior abstração em comparação com mecanismos de sincronização de nível mais baixo, como semáforos

Além dos métodos sincronizados, os monitores também oferecem variáveis de condição, que permitem que os threads esperem por condições específicas e notifiquem outros threads quando essas condições forem satisfeitas.

### Monitores em Java

Em Java, o conceito de monitor está diretamente integrado à linguagem. Cada objeto Java possui implicitamente um monitor, que pode ser ativado pela palavra-chave «synchronized». O uso de monitores em Java ocorre de duas maneiras:

1. Métodos sincronizados: ao colocar a palavra-chave «synchronized» antes de uma declaração de método, todo o corpo do método (junto com todos os outros métodos sincronizados correspondentes da classe) se torna uma seção crítica.
2. Blocos sincronizados: ao usar o bloco «synchronized» dentro de um método, um trecho de código específico pode ser definido como área crítica.

Exemplo de um método sincronizado:

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Exemplo de um bloco sincronizado:

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

Na grande maioria dos casos, por razões de desempenho, a segunda variante com blocos sincronizados é preferível.

### Exclusão mútua com monitores

A exclusão mútua é imposta automaticamente nos monitores. Quando um thread entra em um método sincronizado ou em um bloco sincronizado, ele adquire o lock do monitor do objeto correspondente. Outros threads que tentam entrar em métodos ou blocos sincronizados do mesmo objeto são bloqueados e enfileirados na fila de espera do monitor até que o primeiro thread saia do monitor.

### Condições de ordem em monitores

Para cenários de sincronização mais complexos, nos quais os threads precisam esperar por condições específicas, os monitores em Java oferecem os métodos `wait()`, `notify()` e `notifyAll()`. Esses métodos permitem que os threads esperem dentro de um monitor e notifiquem outros threads:

- `wait()`: um thread libera o monitor e espera até ser notificado por outro thread.
- `notify()`: acorda um único thread em espera.
- `notifyAll()`: acorda todos os threads em espera.

Esses métodos devem sempre ser chamados dentro de um contexto sincronizado.

Além disso, o pacote `java.util.concurrent` oferece mecanismos de sincronização avançados como `ReentrantLock` e `Condition`, que permitem um controle mais refinado sobre a sincronização.

:::quiz{src="03-10-monitore.quiz.json"}:::