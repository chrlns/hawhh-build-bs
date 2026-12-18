---
title: Soluções de software para espera ativa
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### Soluções de software para espera ativa

Existem várias soluções de software para a implementação de espera ativa que buscam atender aos requisitos fundamentais da exclusão mútua. Uma solução conhecida é o algoritmo de Peterson, apresentado em 1981 por Gary L. Peterson. Esse algoritmo garante a exclusão mútua para dois processos sem precisar de suporte de hardware.

O algoritmo de Peterson usa duas variáveis compartilhadas:

- `turn`: uma variável que indica qual processo pode entrar na seção crítica em seguida.
- `interested`: uma matriz de booleanos que mostra se um processo está interessado em entrar na seção crítica. Com dois processos P0 e P1, `interested[0]` representa P0 e `interested[1]` representa P1. A variável também é chamada às vezes de `flag`.

Eis o pseudocódigo do algoritmo de Peterson para dois processos:

```
// Variablen für einen kritischen Abschnitt
int turn;  // Initialisiert mit 0 oder 1
boolean interested[2];  // Beide auf false initialisiert

// Prozedur für Prozess Pi (i = 0 oder 1)
void enter_critical_section(int i) {
	int other = 1 - i;     // Index des anderen Prozesses
	interested[i] = true;  // Zeige Interesse am Betreten des kritischen Abschnitts
	turn = other;  // Setze turn auf den anderen Prozess
	while (turn != i && interested[other]) {  // Aktives Warten
		// Warte, bis entweder turn auf i gesetzt wird oder 
		// der andere Prozess nicht mehr interessiert ist
	}
}

void leave_critical_section(int i) {
	interested[i] = false;  // Zeige kein Interesse mehr
}
```

Para explicação em resumo (`interested` também é chamado às vezes de `flag`): o processo Pi declara primeiro interesse (`interested[i] = true`) e então cede prioridade ao outro processo (`turn = 1 - i`). Enquanto `turn != i` **e** o outro processo estiver interessado, Pi permanece no laço (espera ativa). Assim que uma das condições deixa de valer, Pi entra na seção crítica; ao sair, ele define `interested[i]` novamente como `false`.

Um exemplo com P0 e P1:

1. P0 chama `enter_critical_section(0)`: `interested[0] = true`, `turn = 1`.
2. P1 chama `enter_critical_section(1)`: `interested[1] = true`, `turn = 0`.
3. P0 verifica: `turn` agora é 0 (P1 definiu turn em P0), logo a condição do laço `turn != 0` não é satisfeita — P0 sai do laço e entra na seção crítica. P1 verifica: `turn != 1` e `interested[0]` são ambos verdadeiros, P1 espera ativamente.
4. P0 sai da seção: `interested[0] = false`. Com isso, também a condição de espera de P1 é resolvida — P1 entra na seção crítica.

Devido à verificação ativa e frequente das condições, o algoritmo não é eficiente em recursos; em sistemas sem suporte de hardware para sincronização, porém, ele pode ser bastante útil.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::