---
title: Wykorzystywanie luk bezpieczeństwa
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
machine_translated: true
---
Wykorzystywanie luk bezpieczeństwa w systemach operacyjnych i aplikacjach stanowi poważne zagrożenie dla integralności i bezpieczeństwa systemów komputerowych. W tej sekcji dyskutowane są różne techniki wykorzystywania podatności oraz środki zaradcze, które są implementowane w nowoczesnych systemach operacyjnych.

### Ataki przez przepełnienie bufora

Ataki przez przepełnienie bufora należą do klasycznych technik wykorzystywania luk bezpieczeństwa w systemach programowych. W tego rodzaju ataku do bufora zapisuje się więcej danych, niż może on pomieścić, w wyniku czego nadpisywane są sąsiednie obszary pamięci. Może to prowadzić do tego, że napastnik manipuluje przepływem sterowania programu i powoduje wykonanie własnego kodu.

Typowym przykładem przepełnienia bufora jest użycie niebezpiecznych funkcji, takich jak `strcpy` w C, które nie sprawdzają rozmiaru bufora. Przez celowe nadpisanie wskaźnika powrotu na stosie napastnik może przekierować wykonanie programu na dowolny adres, typowo do wstrzykniętego szkodliwego kodu.

### Ochrona wykonania danych i return-to-libc

W odpowiedzi na ataki przez przepełnienie bufora wprowadzono ochronę wykonania danych (Data Execution Prevention, DEP). Nowoczesne procesory wspierają to poprzez bit NX (No-eXecute), który zapobiega wykonywaniu danych w segmentach niebędących kodem. Utrudnia to napastnikom bezpośrednie wykonanie wstrzykniętego kodu.

W odpowiedzi na ten środek ochronny napastnicy opracowali technikę »return-to-libc«. Zamiast wstrzykiwać własny kod, manipuluje się powrotem tak, że wskazuje on na już obecną w pamięci funkcję biblioteczną. Częstym celem jest funkcja `system()` w standardowej bibliotece C, która umożliwia wykonanie dowolnych poleceń powłoki.

### Ataki typu code reuse

Ataki typu code reuse, takie jak programowanie zorientowane na powrót (ROP), stanowią dalszy rozwój podejścia return-to-libc. W tej technice napastnik szuka krótkich sekwencji kodu (tzw. *gadgets*) w istniejącym kodzie programu, które kończą się rozkazem powrotu. Przez sprytne łańcuchowanie tych gadgetów można wygenerować złożone zachowanie, nie wstrzykując własnego kodu.

Ten rodzaj ataku jest szczególnie skuteczny przeciwko systemom z aktywną ochroną wykonania danych, ponieważ wykorzystuje się wyłącznie już obecny, wykonywalny kod.

### Losowanie układu przestrzeni adresowej (ASLR)

Aby utrudnić ataki typu code reuse, wprowadzono losowanie układu przestrzeni adresowej (Address Space Layout Randomization, ASLR). ASLR losuje adresy pamięci segmentów programu i bibliotek przy każdym uruchomieniu programu. Utrudnia to napastnikom przewidywanie dokładnych adresów funkcji lub gadgetów.

Podczas gdy ASLR znacznie poprawia bezpieczeństwo, nie jest nie do pokonania. Napastnicy opracowali techniki omijania ASLR, na przykład przez wykorzystywanie wycieków pamięci lub przez powtarzane ataki, które stawiają na statystyczne prawdopodobieństwa.

### Ataki bez zmiany przepływu sterowania

Nie wszystkie ataki mają na celu zmianę przepływu sterowania programu. Niektóre ataki manipulują zamiast tego wartościami danych, aby wpłynąć na zachowanie programu lub wyekstrahować wrażliwe informacje. Ten rodzaj ataków, często nazywany »Data-Only Attacks«, jest szczególnie trudny do wykrycia i zapobiegnięcia, ponieważ nie powoduje oczywistych anomalii w przebiegu programu.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::
