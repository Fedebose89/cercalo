# CERCALO

**Dicci cosa cerchi. Lo cerchiamo in tutto il mondo.**

[Demo dal vivo](https://fedebose89.github.io/cercalo/) · [Read in English](README.md) · [Specifica prodotto](docs/PRODUCT_SPEC.md) · [Architettura](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contribuire](CONTRIBUTING.md)

![Mockup CERCALO: collega il tuo motore AI in modalità BYOK](docs/assets/01-connect-ai-engine.png)

*Passo 1: colleghi il tuo motore AI — OpenRouter, endpoint compatibile OpenAI, modello locale Ollama/LM Studio oppure demo senza chiave. Il progetto non paga i tuoi token e la chiave non passa da un server del progetto.*

> **Stato onesto:** oggi questa repository contiene un **mockup cliccabile con dati demo chiaramente etichettati**, prompt aperti, contratti per i connettori, esempi e documentazione. **Non cerca ancora portali reali.** Annunci, prezzi, spedizioni e dazi della demo sono inventati. I connettori reali dovranno usare API, feed o accordi con le piattaforme, senza scraping aggressivo. Contatto e acquisto avvengono sul portale originale, con le sue protezioni.

## Il problema

Cercare un libro usato particolare, un attrezzo, un ricambio o un oggetto da collezione significa ripetere la stessa ricerca su molti portali, in più lingue, con nomi diversi e descrizioni incomplete. L'annuncio più economico può diventare caro dopo spedizione e dazi. E se oggi nessuno lo vende, devi ricordarti di cercare di nuovo domani.

## L'idea

CERCALO parte da chi cerca, non da chi vende:

1. **Collega il tuo motore AI (BYOK).** OpenRouter, endpoint compatibile OpenAI, modello locale o demo.
2. **Descrivi o fotografa cosa cerchi.** Basta una frase: oggetto, edizione/modello, condizioni, budget e destinazione.
3. **Guarda l'AI lavorare.** Interpreta varianti, genera traduzioni e sinonimi, interroga i connettori, elimina duplicati, traduce gli annunci e stima il costo totale.
4. **Confronta i risultati nel mondo.** Prezzo, spedizione, dazi stimati, totale, tempi, compatibilità e rischi, spiegati in chiaro.
5. **Mantieni la caccia attiva.** Salva la ricerca e ricevi un avviso quando compare un annuncio compatibile. Pubblica una richiesta “Cerco…” così può rispondere anche chi possiede l'oggetto ma non lo ha ancora messo in vendita.

![Passo richiesta CERCALO con esempio libro raro](docs/assets/02-search-request.png)

*Passo 2: descrivi l'oggetto in linguaggio normale; il mockup simula anche l'allegato di una foto.*

![AI visibilmente al lavoro e risultati confrontati](docs/assets/03-ai-at-work-results.png)

*Passo 3: il lavoro simulato dell'AI si vede in mezzo e si conclude con otto risultati demo pronti da confrontare sul costo totale.*

![CERCALO su mobile con caccia attiva](docs/assets/04-mobile-hunt.png)

*Il mockup è responsive e include caccia attiva, avvisi simulati e richiesta pubblica.*

## Perché BYOK?

CERCALO è **gratuito e open source**. Chi lo ospita non deve pagare i token di tutti: ogni utente collega il proprio motore.

| Opzione | Costo | Note |
| --- | --- | --- |
| OpenRouter | Tuoi crediti o modelli gratuiti disponibili | Partenza semplice, molti modelli |
| Endpoint compatibile OpenAI | Prezzi del tuo provider | Base URL + modello + chiave personale |
| Ollama / LM Studio | Nessun costo token | Modello locale, massima privacy |
| Demo | Gratis, senza chiave | Solo dati inventati |

La chiave resta **nel browser o nell'installazione self-host dell'utente**. Dettagli: [docs/BYOK_AI_ENGINES.md](docs/BYOK_AI_ENGINES.md).

## Prova il mockup

```bash
git clone https://github.com/Fedebose89/cercalo.git
cd cercalo
python3 -m http.server 8080 --directory mockup
# visita http://localhost:8080
# oppure: docker compose up
```

Prova gli esempi libro raro, attrezzo usato e pezzo di ricambio. Annunci e prezzi sono demo.

## Architettura prevista

```text
Browser / app self-host
  ├─ Richiesta: testo, foto, budget, condizioni, destinazione
  ├─ Motore AI dell'utente (BYOK): intento, varianti, traduzioni, matching, rischi
  ├─ Connettori portali: solo API ufficiali, feed o accordi
  ├─ Normalizzazione: valuta, condizioni, venditore, tempi, deduplica
  ├─ Costo totale: prezzo + spedizione + dazi/commissioni stimati
  └─ Caccia attiva: ricerche salvate, avvisi, richiesta pubblica, documenti
```

Nella versione reale niente annunci inventati: ogni risultato dovrà rimandare al portale originale, con fonte e ora di recupero. Nessun acquisto automatico e nessun messaggio automatico senza revisione dell'utente.

## Privacy e sicurezza

Le ricerche possono rivelare collezioni, indirizzi e budget. Il progetto tiene le chiavi sul dispositivo dell'utente, riduce i dati personali inviati ai modelli cloud, supporta modelli locali, permette di cancellare le cacce e lascia il pagamento sul portale originale. Leggi [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md).

## Roadmap

- **Ora:** mockup cliccabile, dati demo, prompt aperti, contratto connettori, esempi, documenti.
- **MVP:** chiamate BYOK dal browser, primi connettori legali, cacce salvate e avvisi.
- **Poi:** più Paesi e lingue, riconoscimento da foto, richieste pubbliche con contatto protetto, immagine self-host, traduzioni.

Dettagli: [docs/ROADMAP.md](docs/ROADMAP.md).

## Contribuire

Chiunque può scaricare, usare, modificare e ridistribuire CERCALO con licenza [MIT](LICENSE). Sono benvenuti connettori basati su API/feed ufficiali, traduzioni, prompt, documentazione, design e test.

Parti da [CONTRIBUTING.md](CONTRIBUTING.md) e dal [Codice di condotta](CODE_OF_CONDUCT.md). Non contribuire scraper che violano i termini delle piattaforme, chiavi reali o dati personali.

## Licenza

[MIT](LICENSE) © 2026 Federico Bosetti. Gratuito come libertà e come prezzo.
