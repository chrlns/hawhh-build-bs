---
title: Podstawy
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
machine_translated: true
---
## Przegląd

Sprawne zarządzanie pamięcią główną jako zasobem najważniejszym zaraz po procesorze jest ważnym zadaniem systemu operacyjnego. W tym rozdziale szczegółowo zajmiemy się pojęciami i technikami zarządzania pamięcią we współczesnych systemach operacyjnych.

Zaczynamy od podstawowych wymagań stawianych zarządzaniu pamięcią główną i przyglądamy się różnym metodom obliczania adresów. Zobaczymy przy tym, jak rozwinęły się pojęcia adresów logicznych i fizycznych oraz jaką rolę przy translacji adresów odgrywa jednostka zarządzania pamięcią (Memory Management Unit, MMU).

Szczególny nacisk w rozdziale położony jest na pojęcie pamięci wirtualnej, które umożliwia wykonywanie programów większych niż dostępna fizyczna pamięć główna. Szczegółowo omówimy metodę stronicowania (paging), w tym działanie tablic stron oraz bufora TLB (Translation Lookaside Buffer).

Szczególną uwagę poświęcimy różnym strategiom zarządzania pamięcią wirtualną, w szczególności strategiom wymiany stron i przydziału pamięci. Omówimy, w jaki sposób strategie te wpływają na wydajność systemu oraz jak można unikać zjawisk takich jak przeładowanie (thrashing).

Na koniec rzucimy okiem na praktyczną implementację zarządzania pamięcią w popularnych systemach operacyjnych, takich jak Unix i Windows.

### Przeładowanie (thrashing)

Przeładowanie (thrashing) to stan, w którym system spędza większość czasu wyłącznie na przenoszeniu stron między pamięcią główną a pamięcią wtórną i z powrotem, zamiast wykonywać użyteczną pracę. Powstaje, gdy łączne zestawy robocze (working sets) wszystkich aktywnych procesów przekraczają fizyczną pamięć główną: błędy stron (page faults) nasilają się, system dalej przenosi strony, błędy stron znów rosną — błędne koło. Typowe objawy to wysoki wskaźnik przenoszenia stron przy jednocześnie niskim obciążeniu CPU. Środkami zaradczymi są sterowanie obciążeniem (load controlling – redukcja liczby aktywnych procesów, np. przez zawieszanie) oraz model zestawu roboczego i model częstości błędów stron (page-fault frequency), w których obserwuje się wskaźnik błędów stron i dostosowuje do niego przydział pamięci.

### Wymagania stawiane zarządzaniu pamięcią główną

Zarządzanie pamięcią główną we współczesnych systemach operacyjnych musi spełniać różne kluczowe wymagania. Jednym z istotnych zadań jest automatyczny przydział i zwalnianie pamięci głównej dla procesów. Odciąża to programistę od ręcznego zarządzania pamięcią i zwiększa efektywność wykorzystania pamięci. Kolejnym ważnym wymaganiem jest przemieszczalność (relokacja) kodu programu w pamięci głównej. Umożliwia to elastyczne wykorzystanie dostępnej pamięci, wymaga jednak dynamicznego obliczania adresów w czasie wykonania.

Równie istotne jest hermetyzowanie każdego procesu poprzez rozdzielne przestrzenie adresowe, aby zapewnić ochronę i kontrolę dostępu. Dzięki temu zapobiega się nieuprawnionemu dostępowi procesów do obszarów pamięci innych procesów. Wreszcie, zarządzanie pamięcią główną musi również wspierać automatyczne przenoszenie procesów do pamięci wtórnej. Pozwala to utrzymywać w systemie jednocześnie więcej procesów, niż wynosi fizyczna pamięć główna.

:::quiz{src="04-01-grundlagen.quiz.json"}:::
