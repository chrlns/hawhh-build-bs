---
title: Strategie przeciwko zakleszczeniom
chapter: 03-synchronisation
lesson: 03-18-strategien-gegen-deadlocks
order: 18
machine_translated: true
---
### Strategie przeciwko zakleszczeniom

Istnieją cztery główne strategie postępowania z zakleszczeniami.

#### Zapobieganie zakleszczeniom (deadlock prevention)

Ta strategia ma na celu uczynienie strukturalnie niemożliwym przynajmniej jednego z czterech niezbędnych warunków zakleszczeń:

- **Zniesienie wzajemnego wykluczania:** Często nie jest to możliwe, ponieważ wiele zasobów wymaga wyłącznego dostępu.
- **Zapobieganie »posiadaniu i oczekiwaniu«:** Procesy muszą zażądać wszystkich potrzebnych zasobów naraz. Może to prowadzić do nieefektywnego wykorzystania zasobów.
- **Wprowadzenie wywłaszczenia:** Zasoby mogą być siłą odbierane procesom. Dla wielu typów zasobów nie jest to praktykowane.
- **Unikanie oczekiwania cyklicznego:** Zasoby są żądane w ustalonej kolejności. Może to ograniczać elastyczność systemu, jest jednak często jedyną praktyczną możliwością przy programowaniu.

#### Unikanie zakleszczeń (deadlock avoidance)

W tej strategii system jest nieustannie monitorowany, aby zapewnić, że nigdy nie wejdzie w niebezpieczny stan, który mógłby prowadzić do zakleszczenia. Znanym algorytmem do tego celu jest algorytm bankiera Dijkstry:

- Algorytm sprawdza przy każdym żądaniu zasobu, czy przydział nie prowadziłby do niebezpiecznego stanu.
- Stan uznaje się za bezpieczny, jeśli istnieje kolejność, w której wszystkie procesy mogą spełnić swoje maksymalne żądania zasobów i zakończyć się.
- Zasoby są przydzielane tylko wtedy, gdy wynikowy stan jest bezpieczny.

Algorytm bankiera wymaga jednak wiedzy z wyprzedzeniem o maksymalnych żądaniach zasobów wszystkich procesów, co w praktyce często nie jest dostępne.

#### Wykrywanie i usuwanie zakleszczeń (deadlock detection and recovery)

Ta strategia pozwala na wystąpienie zakleszczeń, ale stara się je rozpoznać i rozwiązać:

- **Wykrywanie:** System jest analizowany okresowo lub przy podejrzeniu zakleszczenia, często z pomocą grafów przydziału zasobów lub wariantów algorytmu bankiera.
- **Usuwanie:** Po wykryciu zakleszczenia można podjąć różne środki:
  - Przerwanie jednego lub kilku uczestniczących procesów
  - Siłowe odebranie zasobów
  - Przywrócenie procesów do wcześniejszego, bezpiecznego stanu (rollback)

#### Heurystyki systemu operacyjnego

W praktyce wiele systemów operacyjnych stosuje heurystyczne podejścia, aby unikać zakleszczeń lub minimalizować ich skutki:

- Ograniczenia czasowe dla zajmowania zasobów
- Priorytetyzacja procesów
- Użycie menedżerów zasobów (np. spooling dla drukarek)
- Regularne sprawdzanie i kończenie długo zablokowanych procesów

Te heurystyki nie oferują gwarancji przeciwko zakleszczeniom, mogą jednak być skuteczne w wielu praktycznych scenariuszach.

Podsumowując można stwierdzić, że wybór strategii zakleszczeń zależy od konkretnych wymagań i właściwości systemu. Podczas gdy zapobieganie i unikanie zakleszczeń mogą być preferowane w systemach krytycznych pod względem bezpieczeństwa, w wielu ogólnych zastosowaniach heurystyczne podejścia są często praktyczniejsze ze względu na ich elastyczność i mniejszy narzut.

:::quiz{src="03-18-strategien-gegen-deadlocks.quiz.json"}:::
