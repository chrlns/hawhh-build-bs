---
title: System operacyjny jako interfejs do sprzętu
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
machine_translated: true
---
### System operacyjny jako interfejs do sprzętu

System operacyjny pełni rolę warstwy pośredniczącej między sprzętem fizycznym a oprogramowaniem aplikacyjnym. Realizuje przy tym następujące funkcje:

- Abstrakcja złożonych szczegółów sprzętowych
- Udostępnianie znormalizowanego interfejsu programistycznego (API) dla aplikacji
- Zarządzanie dostępem do zasobów sprzętowych
- Koordynacja konkurencyjnych żądań różnych aplikacji
- Uproszczenie korzystania ze sprzętu przez programy aplikacyjne
- Udostępnianie jednolitego interfejsu dla różnych komponentów sprzętowych
- Umożliwienie przenoszenia oprogramowania między różnymi platformami sprzętowymi

W strukturze systemu komputerowego system operacyjny znajduje się między sprzętem (w tym BIOS/firmware) a programami aplikacyjnymi. Stanowi zatem istotną warstwę pośrednią, która ukrywa przed aplikacjami i użytkownikami złożoność leżącego poniżej sprzętu.

:::image{src="../media/rechner-schichten.svg" alt="Model warstwowy: programy aplikacyjne nad systemem operacyjnym nad sprzętem, dostęp tylko przez wywołania systemowe" caption="System operacyjny jako warstwa pośrednicząca między sprzętem a aplikacjami"}:::
Programy aplikacyjne muszą być w stanie korzystać ze sprzętu systemu komputerowego, w przeciwnym razie w ogóle nie mogłyby być wykonywane. Aby te programy aplikacyjne nie musiały być pracochłonnie dostosowywane do najróżniejszego sprzętu, system operacyjny udostępnia znormalizowane interfejsy dla programów aplikacyjnych.

Przykład: Edytor tekstu chce wczytać plik i dlatego wywołuje funkcję systemową `open`, a następnie `read`. Żądany plik zostaje otwarty, a jego zawartość zwrócona do edytora tekstu.

Bez tych dwóch funkcji systemowych edytor tekstu musiałby przynajmniej zrobić następujące rzeczy: na podstawie ścieżki pliku zidentyfikować fizyczny nośnik danych (np. dysk SSD), następnie przekazać kontrolerowi SSD informację, że należy odczytać pierwszy blok systemu plików, poczekać, aż blok zostanie wczytany, przeszukać blok po bloku katalog, podkatalog itd., ustalić, które bloki danych należą do pliku, polecić kontrolerowi SSD odczytanie tych bloków itd.

Równolegle trzeba by zadbać o to, żeby kursor myszy się poruszał, podczas gdy niecierpliwy użytkownik czeka na wczytanie pliku, itd.

Widzą Państwo: system operacyjny zdejmuje z aplikacji całą masę irytującej pracy! Pełni rolę rodzaju »rozszerzonej maszyny« (Tanenbaum 1995, s. 5), która sprawia, że komputer dla aplikacji i użytkowników jawi się jako jednostka abstrakcyjna, łatwiejsza w obsłudze. Ukrywa złożoność i indywidualność interfejsów sprzętowych za uproszczonymi i ujednoliconymi interfejsami systemu operacyjnego. W ten sposób komputer staje się »Black Box«, której wewnętrzna złożoność pozostaje w dużej mierze niewidoczna dla użytkownika i programów aplikacyjnych.

Programy aplikacyjne można zatem również stosunkowo łatwo przenosić z jednego systemu operacyjnego na inny, o ile interfejsy (w większości) pozostają takie same. API POSIX jest takim znormalizowanym interfejsem systemu operacyjnego, stosowanym przede wszystkim w systemach podobnych do Uniksa. Definiuje w szczególności wywołania systemowe i funkcje powłoki.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::
