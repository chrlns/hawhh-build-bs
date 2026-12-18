---
title: Block Devices e Character Devices
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
machine_translated: true
---
### Block Devices e Character Devices

*I Block Devices* trasmettono i dati sempre a blocchi, tipicamente di dimensioni comprese tra 512 e 32768 byte. Una caratteristica essenziale è l'accesso casuale a questi blocchi di dati, poiché ogni blocco è indirizzabile direttamente. I dischi rigidi e le SSD sono esempi classici di Block Devices.

*Gli Character Devices* invece inviano o ricevono un flusso continuo di caratteri, che non sono indirizzabili singolarmente. Rappresentanti tipici sono mouse, tastiere e dispositivi di rete. L'accesso a un Character Device, ad esempio la lettura da un socket, avviene carattere per carattere, sebbene in molti punti vengano naturalmente utilizzati buffer (o si possa utilizzarli) che ci consentono anche di elaborare i dati a blocchi. Tuttavia questi blocchi non sono indirizzabili e riceviamo sempre solo il blocco successivo.

È importante notare che questa distinzione non è sempre univoca. Alcuni dispositivi, come le chiavi USB, possono funzionare sia come Block Device sia come Character Device a seconda del contesto.

### Controller e relativo funzionamento

I controller sono componenti essenziali dell'architettura di I/O, che fungono da intermediari tra il processore principale e i dispositivi di input/output. Possono essere integrati nella scheda madre, realizzati come schede di espansione separate o implementati direttamente nel dispositivo stesso. I loro compiti principali comprendono il controllo e la supervisione dei dispositivi collegati.

Un tipico controller dispone di almeno due interfacce: una per la comunicazione con il processore o la memoria principale e una per il controllo del dispositivo specifico. Inoltre, i controller possiedono di norma una memoria interna (buffer) e registri speciali per il controllo e la supervisione dello stato.

La comunicazione tra sistema operativo e controller avviene tramite diversi meccanismi, illustrati più in dettaglio nella sezione seguente.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::