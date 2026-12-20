---
title: Planowanie wieloprocesorowe
chapter: 02-prozesse
lesson: 02-10-multiprozessor-scheduling
order: 10
machine_translated: true
---
Dotychczas omawiane algorytmy planowania zakładały, że CPU jest pojedynczym zasobem, który jest albo zajęty, albo wolny. Odpowiada to jednak najczęściej nie rzeczywistości, ponieważ obecnie nawet mikrokontrolery są wyposażone w wiele rdzeni CPU. W najprostszym przypadku są to dwa lub więcej identycznych rdzeni CPU, zasób CPU jest zatem wielokrotny. Planer musi zatem rozdzielać procesy gotowe do obliczeń na wiele rdzeni w taki sposób, aby były one równomiernie obciążone. W razie potrzeby działające procesy muszą również zostać przesunięte na inny rdzeń. Przy tym planer musi również uwzględniać efektywność pamięci podręcznych procesora, które przy przesunięciu na inny rdzeń mogą stać się nieprawidłowe. Dodatkowo trzeba uwzględnić zużycie energii (szczególnie ważne dla urządzeń mobilnych) oraz ciepło odpadowe, ponieważ to ostatnie jest coraz częściej czynnikiem ograniczającym wydajność systemów komputerowych.

Bardziej złożone CPU dla systemów desktopowych lub urządzeń mobilnych dysponują kilkoma typami rdzeni CPU, na przykład słabszymi rdzeniami, które potrzebują mało energii, oraz mocnymi rdzeniami do maksymalnych wymagań wydajnościowych. Trzeba zatem w pewnym stopniu stanąć na wysokości zadania pogodzenia różnych wymagań na heterogenicznych rdzeniach CPU.

### Symetryczne wieloprocesowanie (SMP)

*[w przygotowaniu]*

### Time-Sharing z wspólnymi kolejkami priorytetowymi

W tym podejściu system używa jednej wspólnej kolejki gotowych (Ready-Queue) z kolejkami priorytetowymi dla wszystkich dostępnych CPU. Gdy tylko CPU zwalnia się, przydziela się jej proces (lub wątek) o najwyższym priorytecie z wspólnej kolejki.

Ta metoda oferuje zaletę prostej implementacji i dobrego rozłożenia obciążenia, ponieważ wszystkie CPU mają równoprawny dostęp do całej puli dostępnych procesów. Może jednak prowadzić do problemów, gdy procesy często przełączają się między różnymi CPU, co może pogarszać efektywność pamięci podręcznej. Również w systemach z heterogenicznymi rdzeniami CPU wspólna kolejka jest niekorzystna.

### Time-Sharing z własnymi kolejkami priorytetowymi

W przeciwieństwie do poprzedniego podejścia, w tej metodzie każda CPU dysponuje własnymi kolejkami priorytetowymi. Przy tworzeniu proces (lub wątek) jest najpierw przypisywany do określonej CPU, typowo tej z najkrótszą kolejką.

Istotną zaletą tego podejścia jest poprawiona lokalność pamięci podręcznej (cache affinity), ponieważ procesy są zwykle wykonywane na tej samej CPU i mogą tym samym korzystać z danych już obecnych w pamięci podręcznej. Aby zapewnić równomierne obciążenie, CPU ma pozwolenie na »kradzież« procesów od innych CPU (Work Stealing), jeśli jej własne kolejki są całkowicie puste.
