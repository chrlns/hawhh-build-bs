---
title: WebAuthn i klucze dostępu (Passkeys)
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
machine_translated: true
---
### WebAuthn i klucze dostępu (Passkeys)

WebAuthn (Web Authentication) jest nowoczesnym standardem uwierzytelniania w sieci Web, opracowanym przez sojusz FIDO Alliance i World Wide Web Consortium (W3C). Umożliwia on bezpieczne logowania bez haseł dzięki silnemu uwierzytelnianiu wieloskładnikowemu.

Koncepcja kluczy dostępu (passkeys) opiera się na WebAuthn i stanowi przyjazne dla użytkownika wdrożenie. Klucze dostępu działają na zasadzie kryptografii klucza publicznego:

1. Przy rejestracji uwierzytelnacz (np. smartphone lub specjalny klucz bezpieczeństwa) generuje parę kluczy.
2. Klucz publiczny jest wysyłany do usługi i powiązany z kontem użytkownika.
3. Klucz prywatny pozostaje bezpiecznie zapisany na urządzeniu użytkownika.
4. Przy logowaniu usługa żąda podpisu, który jest tworzony kluczem prywatnym i weryfikowany kluczem publicznym.

Zalety WebAuthn i kluczy dostępu (passkeys) są różnorodne:

- Zwiększone bezpieczeństwo: ochrona przed phishingiem, kradzieżą haseł i wielokrotnym wykorzystywaniem haseł
- Poprawiona przyjazność dla użytkownika: prostsze i szybsze logowanie bez konieczności zapamiętywania złożonych haseł
- Ochrona danych: minimalizacja ryzyka wycieków danych, ponieważ żadne wrażliwe dane logowania nie są zapisywane na serwerach

Implementacja WebAuthn i kluczy dostępu (passkeys) stanowi stosunkowo bezpieczniejsze i bardziej przyjazne dla użytkownika uwierzytelnianie. Łączy ona zalety uwierzytelniania przez posiadanie (urządzenie użytkownika) z metodami biometrycznymi lub PIN-ami do lokalnego odblokowania, co umożliwia solidne uwierzytelnianie wieloskładnikowe.

Podsumowując można stwierdzić, że nowoczesne systemy operacyjne i aplikacje coraz częściej stawiają na kombinację różnych mechanizmów uwierzytelniania, aby osiągnąć optymalny kompromis między bezpieczeństwem a przyjaznością dla użytkownika. Wybór odpowiedniej metody zależy od specyficznych wymagań systemu, potrzeby bezpieczeństwa i kontekstu użytkowania.

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::
