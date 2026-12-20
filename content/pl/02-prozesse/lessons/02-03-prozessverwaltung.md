---
title: Stany i zarządzanie procesami
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
machine_translated: true
---
### Pseudo-równoległość

We współczesnych systemach operacyjnych iluzję równoległości tworzy pojęcie zwane pseudo-równoległością lub wieloprogramowością (Multiprogramming). To pojęcie umożliwia pozorne wykonywanie wielu procesów jednocześnie, nawet gdy dostępny jest tylko jeden procesor. Choć dziś zwykle dostępnych jest kilka rdzeni CPU, liczba procesów jest zwykle znacznie większa niż liczba rdzeni CPU. W pamięci operacyjnej znajduje się zatem jednocześnie kilka procesów, które konkurują o dostępne zasoby, w szczególności o czas CPU. System operacyjny przeprowadza regularną zmianę aktywnego procesu, przy czym przy każdej zmianie zapisywana jest zawartość rejestrów, czyli kontekst procesu. Ten proces nazywa się zmianą kontekstu. Przydział CPU procesowi odbywa się przez specjalny komponent systemu operacyjnego, tzw. planer (Scheduler). Pseudo-równoległość osiąga się dzięki szybkiej zmianie między procesami, która zwykle nie jest postrzegalna dla użytkownika ($< 50$ ms). Poprawia to postrzeganą wydajność systemu kosztem ogólnej efektywności, ponieważ czas CPU jest potrzebny planerowi.

### Stany procesów

W trakcie swojego istnienia proces przechodzi przez różne stany.

Podstawowe stany, które może przyjąć proces, to:

- Gotowy (Ready): proces jest gotowy do wykonania i czeka na przydzielenie CPU przez planer.
- Wykonywany (Running): proces jest aktualnie wykonywany przez CPU.
- Zablokowany (Waiting): proces czeka na zdarzenie, np. zakończenie operacji we/wy.

Oprócz tych głównych stanów istnieją jeszcze stany »Utworzony« (przy tworzeniu procesu) i »Zakończony« (na końcu procesu). Przejście między tymi stanami jest sterowane przez system operacyjny i opiera się na decyzjach planowania i zdarzeniach systemowych. Proces w stanie »Gotowy« może zostać wybrany przez planer i przełączony w stan »Wykonywany«. Wykonujący się proces może zostać przez upłynięcie kwantu czasu (preemption) ponownie przełączony w stan »Gotowy« lub przejść w stan »Zablokowany« na skutek operacji blokującej. Gdy tylko nastąpi oczekiwane zdarzenie, zablokowany proces wraca w stan »Gotowy«.

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="Diagram stanów: Nowy, Gotowy, Wykonywany, Zablokowany, Zakończony z przejściami" caption="Model stanów procesu w przeglądzie"}:::

### Tworzenie procesów

Tworzenie nowych procesów odbywa się w systemach operacyjnych nieustannie i z różnych powodów. Do głównych powodów należą inicjalizacja systemu przy uruchamianiu, przy której uruchamiane są procesy początkowe, takie jak procesy pierwszoplanowe dla interakcji z użytkownikiem i procesy tła (demony lub usługi). Innymi okazjami są wywołania systemowe przez działające procesy, żądania użytkowników przez uruchamianie programów oraz inicjowanie zadań wsadowych w systemach przetwarzania wsadowego. Implementacja tworzenia procesów odbywa się zwykle przez wywołanie systemowe.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::
