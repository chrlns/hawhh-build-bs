---
title: Implementacja procesów i wątków
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
machine_translated: true
---
### Implementacja w Unix/Linux

W systemach Unix/Linux implementacja procesów i wątków opiera się na jednolitym pojęciu, nazywanym »Task«. Każdy task, czy to proces, czy wątek, jest identyfikowany przez jednoznaczny identyfikator taska. Ta architektura umożliwia jądru traktowanie procesów i wątków w dużej mierze jednakowo, co z pewnością jest efektywne.

Tworzenie procesów w Unix/Linux odbywa się tradycyjnie przez wywołanie systemowe `fork()`. To wywołanie tworzy dokładną kopię procesu wywołującego, przy czym nowy proces nazywany jest procesem potomnym. Wywołanie `fork()` zwraca się dwukrotnie: raz w procesie nadrzędnym i raz w nowo utworzonym procesie potomnym. Aby wykonać różny kod w procesie nadrzędnym i potomnym, sprawdza się wartość zwracaną `fork()`: jeśli wynosi 0, znajdujemy się w procesie potomnym.

Do implementacji wątków Linux oferuje specjalną wersję polecenia `fork()`: `clone()`[^fn1]. Wywołanie systemowe `clone()` daje możliwość precyzyjnego określenia za pomocą parametrów, jaka część wspólnego kontekstu procesu i przestrzeni adresowej ma być współdzielona. Umożliwia to precyzyjną kontrolę nad tym, które zasoby mają być dzielone między procesem nadrzędnym a nowo utworzonym taskiem.

Pierwsze implementacje fork były nieefektywne, ponieważ rzeczywiście kopiowano pamięć procesu nadrzędnego. Dziś nie robi się tego już, ponieważ dzięki pamięci wirtualnej możliwe jest współdzielenie pamięci z procesem nadrzędnym tak długo, aż dojdzie do zapisu (copy on write). Jeśli po fork następuje wywołanie systemowe exec, to zbędne kopiowanie odpada. Obecnie w API POSIX istnieje również wywołanie systemowe posix_spawn, które upraszcza tworzenie kompletnie nowego procesu.

### Implementacja w Windows

W przeciwieństwie do Unix/Linux, Windows podąża innym podejściem przy implementacji procesów i wątków. Windows oferuje pełne i natywne wsparcie dla wątków, które są postrzegane jako podstawowe jednostki wykonania. Procesy w Windows służą przede wszystkim jako kontenery zasobów, podczas gdy wątki stanowią właściwe jednostki wykonywalne.

Tworzenie procesów w Windows odbywa się przez wywołanie systemowe `CreateProcess()`. To wywołanie jest obszerniejsze niż unixowe `fork()` i łączy funkcjonalność `fork()` i `exec()` w jednym wywołaniu. `CreateProcess()` tworzy nowy proces i jednocześnie wczytuje kod programu do przestrzeni adresowej nowego procesu. Wywołanie zwraca »uchwyt« (Handle) do nowego procesu, który służy jako referencja obiektu do dalszych operacji.

Wątki w Windows są tworzone przez wywołanie API `CreateThread()`. Każdy wątek w Windows jest wątkiem jądra (Kernel-Level-Thread), co oznacza, że planowanie odbywa się bezpośrednio przez jądro systemu operacyjnego. Windows oferuje szereg funkcji API do zarządzania wątkami, w tym `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()` i `CloseHandle()`.

Ważną różnicą w porównaniu z Unix/Linux jest to, że Windows nie utrzymuje automatycznej relacji rodzic–potomek między procesami po ich utworzeniu. Zamiast tego Windows oferuje możliwość grupowania procesów za pomocą tzw. obiektów job (wywołanie systemowe `CreateJobObject()`), co umożliwia wspólne zarządzanie procesami.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::
