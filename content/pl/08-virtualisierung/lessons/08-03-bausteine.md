---
title: Techniczne elementy składowe wirtualizacji
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
machine_translated: true
---
### Wirtualny procesor CPU

Wirtualny procesor (VCPU) reprezentuje stan CPU dla maszyny VM. VMM przełącza się przy zmianie kontekstu z procesu maszyny VM na stan VCPU. Jeden VCPU na maszynę VM oznacza, że na hoście działa jeden proces maszyny VM przypadający na maszynę VM.

### Trap-and-Emulate

Trap-and-Emulate to mechanizm umożliwiający wykonywanie przez maszynę VM kodu jądra dla jej systemu operacyjnego gościa. Proces maszyny VM działa zwykle w trybie użytkownika gospodarza. Jeśli maszyna VM wykonuje kod uprzywilejowany, wymagający fizycznego trybu jądra, powoduje to na hoście błąd, który jest przechwytywany przez trap w VMM. VMM emuluje następnie uprzywilejowaną instrukcję i aktualizuje VCPU.

### Binary Translation

Binary Translation to metoda, w której VMM zastępuje uprzywilejowane instrukcje systemu gościa instrukcjami nieuprzywilejowanymi, które modyfikują stan VCPU zgodnie z życzeniem. VMM musi przy tym wyprzedzać wykonanie VCPU. Cache'owanie może tu poprawić wydajność.

### Nested Page Tables (NPTs)

Nested Page Tables, znane również jako Second Level Address Translation (SLAT), to metoda, w której procesor CPU obsługuje dodatkowy poziom stronicowania, przezroczysty dla systemów operacyjnych gości. Bez wsparcia procesora nazywane są one Shadow Page Tables. Przy wsparciu procesora nazywane są Extended Page Tables (EPT).

:::quiz{src="08-03-bausteine.quiz.json"}:::
