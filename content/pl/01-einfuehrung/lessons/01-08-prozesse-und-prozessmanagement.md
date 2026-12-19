---
title: Procesy i zarządzanie procesami
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
machine_translated: true
---
### Procesy i zarządzanie procesami

Procesy są jednostkami wykonywania w systemie operacyjnym. *Proces* jest w istocie programem wykonywalnym wczytanym do pamięci. Każdy proces ma własną przestrzeń adresową i może uruchamiać kolejne procesy, co prowadzi do drzewiastej struktury procesów.

*Zarządzanie procesami* jest jednym z głównych zadań systemu operacyjnego. Obejmuje tworzenie, planowanie i kończenie procesów oraz przydzielanie zasobów. Procesy mogą komunikować się z jądrem za pomocą wywołań systemowych i oddziaływać ze sobą nawzajem dzięki różnym mechanizmom komunikacji międzyprocesowej (IPC).

Ważnym aspektem zarządzania procesami jest *planowanie (scheduling)*, w którym decyduje się, który proces kiedy otrzymuje czas CPU. Nowoczesne systemy operacyjne wykorzystują złożone algorytmy planowania, aby zapewnić sprawiedliwe i efektywne wykorzystanie zasobów CPU.

### Systemy plików

Systemy plików są centralnym pojęciem w systemach operacyjnych. Organizują i zarządzają danymi na nośnikach pamięci w postaci plików i katalogów. W systemach podobnych do Uniksa stosuje się koncepcję »wszystko jest plikiem«, tzn. również komponenty sprzętowe są przedstawiane jako plik (plik urządzenia) i w wielu przypadkach można je również w ten sposób odczytywać i zapisywać.

Systemy plików wykorzystują strukturę hierarchiczną, w której pliki są zorganizowane w katalogach. Każdy proces ma katalog roboczy w drzewie katalogów systemu plików. Katalog roboczy można zmienić za pomocą wywołań systemowych. Systemy plików oferują abstrakcje takie jak pliki i katalogi, niezależnie od leżącego u podstaw sprzętu, oraz implementują kontrolę dostępu i mechanizmy bezpieczeństwa.

Nowoczesne systemy operacyjne często obsługują kilka typów systemów plików, przy czym wiele systemów operacyjnych posiada własny domyślny system plików. Windows wykorzystuje na przykład NTFS, Linux często ext4, a FreeBSD stawia na nowoczesny system plików ZFS. Wiele systemów plików jest zbudowanych podobnie wewnętrznie i wykorzystuje podobne koncepcje, np. journalowanie (journaling), w którym operacje zapisu są najpierw zapisywane w rodzaju protokołu, aby w przypadku awarii zasilania integralność systemu plików mogła zostać szybciej przywrócona.

### Wywołania systemowe

Wywołania systemowe (syscalle) są interfejsem między programami aplikacyjnymi a systemem operacyjnym. Umożliwiają kontrolowany dostęp do zasobów systemowych i stanowią krytyczną granicę bezpieczeństwa między trybem użytkownika a trybem jądra.

Typowe wywołania systemowe obejmują operacje takie jak odczyt i zapis plików, tworzenie i kończenie procesów oraz zarządzanie pamięcią. POSIX definiuje znormalizowany interfejs dla wywołań systemowych w systemach podobnych do Uniksa, podczas gdy Windows udostępnia API Win32 jako interfejs do funkcji systemowych.

:::info{title="Wywołania systemowe"}
Implementacja wywołań systemowych różni się w zależności od architektury. Na przykład na procesorach x86/amd64 wywołania systemowe są często inicjowane przez specjalne instrukcje, takie jak `int 0x80` lub `syscall`. Mechanizmy te umożliwiają bezpieczne przejście z trybu użytkownika do trybu jądra, gdzie wykonywana jest właściwa funkcja systemowa.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::
