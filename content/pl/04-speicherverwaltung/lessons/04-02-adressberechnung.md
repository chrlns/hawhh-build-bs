---
title: Obliczanie adresów
chapter: 04-speicherverwaltung
lesson: 04-02-adressberechnung
order: 2
machine_translated: true
---
### Obliczanie adresów

Przy obliczaniu adresów rozróżnia się adresy logiczne (wirtualne) i fizyczne. Adresy logiczne są odwołaniami do miejsc w pamięci, bez znajomości ich rzeczywistego adresu w pamięci głównej. Translacja na adresy fizyczne musi zostać wykonana przez system (system operacyjny lub sprzęt). Adresy fizyczne są natomiast absolutnymi adresami miejsc w rzeczywistej pamięci głównej.

Dynamiczna translacja adresów w czasie wykonania jest centralnym zadaniem jednostki zarządzania pamięcią (Memory Management Unit, MMU). W większości systemów komputerowych MMU jest już częścią procesora CPU. Odwzorowuje ona adresy logiczne na rzeczywiste adresy w pamięci głównej.

Jedną z *historycznych* metod translacji adresów było stosowanie rejestru bazowego i rejestru limitu. Rejestr bazowy zawiera adres początkowy obszaru pamięci procesu. Rzeczywisty adres oblicza się przez dodanie adresu logicznego do wartości rejestru bazowego. Rejestr limitu określa adres końcowy obszaru pamięci procesu i służy do wykrywania naruszeń ochrony.

Proces kompilacji, konsolidacji (linkingu) i ładowania programu do pamięci głównej ilustruje różne etapy obliczania adresów. Kompilator najpierw generuje adresy logiczne dla poszczególnych modułów programu. Konsolidator (linker) łączy te moduły, tworząc jednolitą logiczną przestrzeń adresową. Dopiero przy ładowaniu programu adresy logiczne są odwzorowywane na rzeczywiste adresy w pamięci głównej poprzez ustawienie rejestru bazowego.

Te stosunkowo proste metody zostały zastąpione przez koncepcję pamięci wirtualnej.

### Proste metody przydziału i zwalniania

Istnieje różne (częściowo historyczne) metody przydziału i zwalniania pamięci głównej. Przy partycjonowaniu stałym pamięć główna dzielona jest na z góry ustaloną liczbę partycji. Każdy proces zajmuje dokładnie jedną partycję. Umożliwia to prosty zarząd, często prowadzi jednak do nieefektywnego wykorzystania pamięci przez wewnętrzną fragmentację. Istnieją warianty o jednakowej lub różnej wielkości partycji.

Partycjonowanie dynamiczne jest bardziej elastyczne. Partycje o zmiennej liczbie i wielkości są tu dopasowywane do procesów. Umożliwia to efektywniejsze wykorzystanie pamięci, wymaga jednak bardziej złożonych algorytmów zarządzania. Ważne strategie umieszczania to First-Fit (pierwsza pasująca partycja), Next-Fit (kolejna pasująca partycja od ostatniego przydziału) i Best-Fit (partycja o najmniejszej fragmentacji wewnętrznej).

*[w przygotowaniu]*

### Aspekty implementacji

Przy implementacji zarządzania pamięcią stosuje się różne techniki. Jedną z możliwości jest wykorzystanie map bitowych (bitmaps), w których każdej jednostce pamięci przypisany jest bit wskazujący stan zajętości. Umożliwia to kompaktową reprezentację, utrudnia jednak wyszukiwanie ciągłych wolnych obszarów.

Alternatywna implementacja wykorzystuje listy powiązane (»listy wolnych obszarów«). W podwójnie powiązanej liście dla każdego wolnego obszaru pamięci zapisywany jest adres początkowy i długość. Ułatwia to zarządzanie ciągłymi wolnymi obszarami, wymaga jednak większego nakładu zarządzania przy zmianach.

*[w przygotowaniu]*

Ważnym aspektem zarządzania pamięcią jest przenoszenie procesów do pamięci wtórnej. Jeśli nie wszystkie procesy mogą być jednocześnie utrzymywane w pamięci głównej, należy zaimplementować mechanizmy czasowego przenoszenia na pamięć wtórną (swapping).

Najbardziej zaawansowaną (a dziś najpowszechniej stosowaną) metodą jest pamięć wirtualna, która umożliwia automatyczny, przezroczysty dla programisty podział i przenoszenie do pamięci wtórnej części procesów.
