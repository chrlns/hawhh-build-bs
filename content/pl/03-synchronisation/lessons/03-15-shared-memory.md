---
title: Współdzielona pamięć (Shared Memory)
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
machine_translated: true
---
### Współdzielona pamięć (Shared Memory)

Współdzielona pamięć (shared memory) jest efektywnym mechanizmem komunikacji między procesami w systemach UNIX, który pozwala kilku procesom na dostęp do wspólnego obszaru pamięci. Umożliwia to szybki transfer danych między procesami, ponieważ nie są wymagane operacje kopiowania.

Użycie współdzielonej pamięci w UNIX odbywa się typowo w trzech krokach:

1. Utworzenie lub wyszukanie regionu współdzielonej pamięci:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Podłączenie do przestrzeni adresowej procesu (»przyłączenie współdzielonej pamięci«):

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Dostęp do wspólnego obszaru pamięci poprzez zwykłe operacje pamięciowe

Przy użyciu współdzielonej pamięci ważne jest, aby pamiętać, że synchronizacja dostępu do wspólnego obszaru pamięci leży w odpowiedzialności programisty. W tym celu trzeba używać dodatkowych mechanizmów synchronizacji, takich jak semafory lub mutexy, aby uniknąć race conditions lub uszkodzenia danych.

### Kolejki komunikatów

Kolejki komunikatów oferują w systemach UNIX ustrukturyzowane podejście do asynchronicznej komunikacji między procesami. Pozwalają procesom na składanie komunikatów w kolejce i odbieranie ich z niej.

Użycie kolejek komunikatów w UNIX odbywa się typowo w następujących krokach:

1. Utworzenie lub dostęp do kolejki komunikatów:

    ```
    msgqid = msgget(key, flag)
    ```

2. Wysyłanie komunikatu:

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Odbieranie komunikatu:

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

Przy operacji `msgrcv` odbiorca może szukać komunikatów określonego typu. Jeśli nie zostanie znaleziony pasujący komunikat, odbiorca może w zależności od ustawionej flagi zostać zablokowany lub otrzymać komunikat o błędzie.

Kolejki komunikatów oferują elastyczną możliwość komunikacji między procesami, w szczególności gdy wymagana jest asynchroniczna, typowana komunikacja. Istnieją jeszcze inne systemy magistrali, które znajdują się raczej na wyższym poziomie aplikacji, np. *dbus*.

### Gniazda (Sockets)

Gniazda (socket) stanowią w systemach UNIX wszechstronny interfejs do komunikacji sieciowej. Umożliwiają zarówno komunikację lokalną, jak i sieciową między procesami.

Użycie gniazd podąża typowo za modelem klient-serwer:

- Serwer tworzy gniazdo, przypisuje je do adresu i określonego numeru portu i czeka na przychodzące połączenia.
- Klienci tworzą gniazdo i łączą się z adresem (plus port) serwera.
- Po udanym połączeniu obie strony mogą wysyłać i odbierać dane.

W Java programowanie gniazd jest wspierane przez klasy w pakiecie `java.net`.

Gniazda oferują elastyczną i wydajną możliwość komunikacji między procesami, w szczególności dla systemów rozproszonych i aplikacji sieciowych. Są fundamentalnym elementem nowoczesnych systemów operacyjnych i stanowią podstawę dla wielu protokołów i usług sieciowych wyższego poziomu.

:::quiz{src="03-15-shared-memory.quiz.json"}:::
