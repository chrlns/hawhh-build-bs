---
title: Espera ativa
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
machine_translated: true
---
A espera ativa, também chamada de «busy waiting», é uma técnica de sincronização na qual um processo verifica continuamente o estado de uma condição até que ela esteja satisfeita. Durante a espera ativa, o processo consome tempo de CPU sem realizar trabalho produtivo. Esse método é tipicamente usado em situações em que se espera que o tempo de espera seja muito curto ou quando não há outros mecanismos de sincronização disponíveis.

O princípio básico da espera ativa pode ser ilustrado por um laço simples:

```
while (!condition) {
    // Kontinuierliches Überprüfen der Bedingung
}
// Bedingung ist erfüllt, Fortfahren mit der Ausführung
// Verhindern, dass andere Prozesse die while-Schleife verlassen
condition = false;

.. // Anweisungen im kritischen Abschnitt

// Kritischen Abschnitt verlassen
condition = true;
```

O problema no código acima é que a verificação da condição no laço while e a entrada na seção crítica por meio do ajuste da variável `condition` não são atômicas. Não podemos ter certeza de que não ocorrerá uma troca de tarefa entre as duas instruções ou de que um segundo processo não executará as mesmas instruções nesse mesmo instante.

Para isso, ou precisamos do suporte do hardware (veja a seção Suporte de hardware: instrução test-and-set) ou precisamos encontrar uma solução de software mais inteligente (veja a seção Soluções de software para espera ativa).

Embora a espera ativa possa ser útil em determinados cenários, ela é frequentemente ineficiente, pois usa ativamente recursos de CPU. No Linux, a espera ativa é usada no kernel em poucos pontos, quando uma técnica de sincronização mais avançada causaria overhead excessivo, por exemplo, quando o kernel precisa aguardar a mudança da condição por apenas poucos ciclos de CPU.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::