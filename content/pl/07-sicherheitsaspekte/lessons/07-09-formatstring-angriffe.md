---
title: Ataki na łańcuch formatu
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
machine_translated: true
---
### Ataki na łańcuch formatu

Ataki na łańcuch formatu wykorzystują podatności w implementacji funkcji takich jak `printf`. Jeśli łańcuch formatu kontrolowany przez użytkownika jest bezpośrednio przekazywany do takiej funkcji, napastnik może użyć specjalnych specyfikatorów formatu, takich jak `%n`, aby nadpisywać dowolne miejsca w pamięci.

Ten rodzaj ataku jest szczególnie podstępny, ponieważ obywa się bez przepełnienia bufora i jest często trudniejszy do wykrycia. Ostrożne obchodzenie się z łańcuchami formatu i używanie bezpiecznych alternatyw, takich jak `snprintf`, są ważnymi środkami zaradczymi.

### Wiszące wskaźniki (Dangling Pointers)

Wiszące wskaźniki powstają, gdy wskaźnik wskazuje na obszar pamięci, który został już zwolniony. Jeśli ten obszar pamięci zostanie później ponownie zaalokowany i wypełniony danymi, wiszący wskaźnik może być użyty do uzyskania dostępu do tych nowych danych lub ich manipulacji.

Ten rodzaj podatności może prowadzić do subtelnych i trudnych do znalezienia błędów, które mogą być wykorzystywane przez napastników. Staranne zarządzanie pamięcią i stosowanie technik takich jak »zerowanie« wskaźników po zwolnieniu mogą pomóc w uniknięciu takich problemów.

### Ataki przez wstrzykiwanie poleceń

Ataki typu wstrzykiwanie poleceń (command injection) występują, gdy niegodne zaufania dane wejściowe są bezpośrednio osadzane w poleceniach systemowych. Klasycznym przykładem jest użycie funkcji `system()` w C z danymi wejściowymi określonymi przez użytkownika.

Na przykład program kopiujący pliki mógłby być zaimplementowany w następujący sposób:

```c
system("cp file1 file2");
```

Jeśli napastnik uzyska kontrolę nad danymi wejściowymi, mógłby wstawić złośliwe polecenia:

```c
system("cp file1 file2; rm -rf /");
```

Spowodowałoby to nie tylko wykonanie zamierzonej funkcji kopiowania, ale również próbę usunięcia całego systemu plików.

Aby zapobiec takim atakom, programiści nigdy nie powinni bezpośrednio osadzać niesprawdzonych danych wejściowych użytkownika w poleceniach systemowych. Zamiast tego należy używać bezpiecznych API, które umożliwiają wyraźne rozróżnienie między poleceniami a danymi.

Podsumowując można stwierdzić, że wykorzystywanie luk bezpieczeństwa jest złożoną dziedziną, która nieustannie się rozwija. Nowoczesne systemy operacyjne implementują różnorodne mechanizmy ochronne, aby utrudnić te ataki. Niemniej jednak czujność programistów i administratorów systemów pozostaje decydująca, aby chronić systemy przed nowymi i rozwiniętymi technikami ataków.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::
