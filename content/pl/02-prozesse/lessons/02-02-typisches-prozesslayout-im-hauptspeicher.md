---
title: Typowy układ procesu w pamięci głównej
chapter: 02-prozesse
lesson: 02-02-typisches-prozesslayout-im-hauptspeicher
order: 2
machine_translated: true
---
### Typowy układ procesu w pamięci głównej

Każdemu procesowi przydzielana jest przestrzeń adresowa w pamięci głównej. Typowo jest to *wirtualna przestrzeń adresowa* (patrz rozdział Pamięć wirtualna), która dla każdego procesu przewiduje własną i kompletną przestrzeń adresową. Układ procesu w pamięci głównej podąża zwykle za określoną strukturą obejmującą różne segmenty.

Ta segmentacja służy efektywnemu zarządzaniu pamięcią procesu i wspiera ważne pojęcia, takie jak ochrona danych i izolacja pamięci między różnymi procesami. Zagadnieniom zarządzania pamięcią przyjrzymy się dokładniej w rozdziale Zarządzanie pamięcią.

Typowy układ procesu składa się z następujących segmentów:

- Kod programu (segment tekstowy/kodowy): zawiera wykonywalne rozkazy programu, pamięć tylko do odczytu, ale wykonywalna
- Dane (segment danych): obejmuje zmienne globalne i dane statyczne, zainicjalizowane i niezainicjalizowane (segment BSS)
- Sterta (segment sterty): obszar dla dynamicznie alokowanej w trakcie działania pamięci (`malloc()` i `free()`)
- Stos (segment stosu): przechowuje zmienne lokalne, parametry wywołań i funkcji oraz adresy powrotu, a także argumenty programu i zmienne środowiskowe
- Obszary mapowane pamięciowo: obszary, w które można np. wmapować duże pliki lub funkcje biblioteczne

Obszar kodu programu jest zwykle tylko do odczytu, podczas gdy pozostałe segmenty są zarówno do odczytu, jak i do zapisu. Dodatkowo segmenty mogą być w zależności od architektury procesora oznaczone jako wykonywalne lub niewykonywalne. Może to zwiększyć bezpieczeństwo, ponieważ np. kod wstrzyknięty do stosu nie może być wykonywany (patrz rozdział [Aspekty bezpieczeństwa](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

Sterta rośnie w niektórych architekturach od niskich do wysokich adresów, podczas gdy stos rośnie w przeciwnym kierunku (patrz rysunek Typowy układ pamięci dla programów C).

:::image{src="../media/prozesslayout.svg" alt="Uproszczony układ procesu: stos na górze, sterta, dane, kod programu na dole" caption="Uproszczony ogólny obraz układu procesu"}:::

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Typowy układ pamięci dla programów C (źródło: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Typowy układ pamięci dla programów C (źródło: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)"}:::

### Implementacja procesów: tablica procesów / blok kontrolny procesu (PCB)

Zarządzanie procesami przez system operacyjny odbywa się za pomocą specjalnych struktur danych, w szczególności tablicy procesów i bloku kontrolnego procesu (PCB). Tablica procesów zawiera dla każdego aktywnego procesu wpis wskazujący na odpowiedni PCB. Blok kontrolny procesu jest złożoną strukturą danych, która przechowuje wszystkie istotne informacje o procesie.

W typowym systemie Unix PCB zawiera m.in. następujące pola:

- ID procesu (PID), ID procesu nadrzędnego (PPID), ID użytkownika (UID), ID grupy (GID)
- Stan procesu (Running, Ready, Blocked itd.) i priorytet
- Zarządzanie pamięcią (wskaźniki na segmenty tekstowy, danych, stosu, tablice stron)
- Zarządzanie plikami (tablica deskryptorów plików, katalog roboczy, katalog główny)
- Informacje kontekstu (zawartość rejestrów z ostatniej zmiany kontekstu, licznik programu, wskaźnik stosu, stan FPU)
- Informacje o planowaniu (kwant czasu, ostatni czas wykonania, czas CPU)
- Obsługa sygnałów (maski sygnałów, oczekujące sygnały)
- ID grupy procesów
- Informacje rozliczeniowe (czas CPU, czas rzeczywisty, czasy procesów potomnych)

:::quiz{src="02-02-typisches-prozesslayout-im-hauptspeicher.quiz.json"}:::
