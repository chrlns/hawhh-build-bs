---
title: Hierarchie procesów
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
machine_translated: true
---
### Hierarchie procesów

W systemach Unix procesy tworzą strukturę hierarchiczną. Każdy proces ma jednoznaczne ID procesu (PID) i jest, z wyjątkiem procesu init (PID 1 lub 0), potomkiem innego procesu. Ta relacja rodzic–potomek pozostaje przez cały okres istnienia procesów. Hierarchia procesów w Unix zaczyna się od procesu init, który podczas inicjalizacji systemu jest uruchamiany jako pierwszy proces. Wszystkie inne procesy są bezpośrednimi lub pośrednimi potomkami tego procesu init. Ta hierarchia umożliwia uporządkowane zarządzanie procesami i wspiera pojęcia takie jak grupy procesów.

Co się dzieje z procesami potomnymi, gdy kończy się proces nadrzędny? To nie jest problem: gdy kończy się proces nadrzędny, jego procesy potomne są zwykle przypisywane do procesu init.

### Zakończenie procesu

Zakończenie procesu, zwane również terminacją procesu, może nastąpić z różnych powodów. Zasadniczo rozróżnia się terminację dobrowolną i niedobrowolną. Dobrowolna terminacja następuje, gdy proces pomyślnie ukończył swoje zadanie lub gdy sam wykrył błąd i w konsekwencji się kończy. Niedobrowolna terminacja może być wywołana przez system operacyjny z powodu poważnych błędów (np. naruszeń ochrony pamięci) lub przez inne procesy za pomocą specjalnych wywołań systemowych (takich jak `kill`[^fn1] w UNIX lub `TerminateProcess`[^fn2] w Windows). Przy terminacji procesu wszystkie zajmowane przez niego zasoby są zwalniane, w tym pamięć operacyjna, otwarte pliki i bufory we/wy. System operacyjny zapewnia, że wszystkie procesy potomne zakończonego procesu są albo zakończone, albo przypisane do innego procesu (zwykle procesu init), aby uniknąć procesów osieroconych.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::
