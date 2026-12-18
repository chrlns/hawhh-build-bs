---
title: WebAuthn e passkey
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
machine_translated: true
---
### WebAuthn e passkey

WebAuthn (Web Authentication) è uno standard moderno per l'autenticazione nel Web, sviluppato dalla FIDO Alliance e dal World Wide Web Consortium (W3C). Esso consente accessi sicuri e senza password tramite un'autenticazione multifattore robusta.

Il concetto di passkey si basa su WebAuthn e rappresenta un'implementazione di facile uso. Le passkey funzionano secondo il principio della crittografia a chiave pubblica:

1. Durante la registrazione l'autenticatore (ad es. uno smartphone o una chiave di sicurezza specifica) genera una coppia di chiavi.
2. La chiave pubblica viene inviata al servizio e collegata all'account dell'utente.
3. La chiave privata rimane memorizzata in sicurezza sul dispositivo dell'utente.
4. Al momento del login il servizio richiede una firma, creata con la chiave privata e verificata con la chiave pubblica.

I vantaggi di WebAuthn e delle passkey sono molteplici:

- Sicurezza aumentata: protezione da phishing, furto di password e riutilizzo di password
- Facilità d'uso migliorata: accesso più semplice e più rapido senza la necessità di ricordare password complesse
- Protezione dei dati: riduzione del rischio di fughe di dati, poiché nessuna credenziale sensibile viene memorizzata sui server

L'implementazione di WebAuthn e delle passkey rappresenta un'autenticazione relativamente più sicura e più facile da usare. Esso combina i vantaggi dell'autenticazione per possesso (il dispositivo dell'utente) con metodi biometrici o PIN per lo sblocco locale, il che consente un'autenticazione multifattore robusta.

In sintesi si può dire che i sistemi operativi e le applicazioni moderne si basano sempre più su una combinazione di diversi meccanismi di autenticazione, per raggiungere un equilibrio ottimale tra sicurezza e facilità d'uso. La scelta del metodo adeguato dipende dai requisiti specifici del sistema, dall'esigenza di sicurezza e dal contesto d'uso.

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::