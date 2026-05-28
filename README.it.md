# zipchat-sentiment-report — Skill per Claude Code

Una skill per Claude Code che genera report di analisi del sentiment dalle conversazioni del tuo account [Zipchat](https://zipchat.ai).

Funziona con **qualsiasi account Zipchat**. Installa la skill, fornisci la tua API key e il Chat ID, e chiedi a Claude in linguaggio naturale.

**🇬🇧 [Read the English instructions →](README.md)**

---

## Cosa fa

Chiedi a Claude cose come:

> *"Fammi il report Zipchat dell'ultima settimana"*
> *"Analizza le conversazioni di maggio 2026"*
> *"Cosa chiedevano i clienti tra il 1 e il 15 maggio?"*

Claude farà automaticamente:
1. Connessione al tuo account Zipchat via Backend API
2. Fetch di tutte le conversazioni nel periodo richiesto
3. Analisi del sentiment di ogni conversazione
4. Report strutturato direttamente nella chat

---

## Contenuto del report

- **Distribuzione del sentiment** — quante conversazioni sono state Positive / Neutre / Negative e perché
- **Analisi per conversazione** — tabella con ogni conversazione: data, numero messaggi, escalation, sentiment, topic, nota sintetica
- **Conversazioni escalate** — elenco delle conversazioni passate a un operatore umano, con il motivo
- **Topic principali** — classifica di cosa hanno discusso di più i clienti
- **Prodotti/temi ricorrenti** — conversazioni di clienti diversi sullo stesso prodotto o problema, raggruppate automaticamente
- **Insight chiave** — osservazioni concrete e azionabili: cosa migliorare e cosa funziona bene

---

## Requisiti

- [Claude Code](https://claude.ai/download) installato sul tuo computer
- Un account Claude
- Python 3.6+ (su Mac è già presente — verifica con `python3 --version` nel Terminale)
- Un account Zipchat con accesso alla Backend API

---

## Installazione passo per passo

### Passo 1 — Scarica il file della skill

Vai alla [release più recente](https://github.com/Koodit/claude-skill-zipchat/releases/latest) e scarica il file `zipchat-sentiment-report.skill`.

> **Come scaricare:** clicca sul file nella sezione "Assets", poi clicca il pulsante Download (o premi `D` sulla tastiera).

### Passo 2 — Apri il Terminale

Su Mac:
- Premi `Cmd + Spazio`, scrivi `Terminale`, premi Invio

Su Windows:
- Premi `Win + R`, scrivi `cmd`, premi Invio

### Passo 3 — Installa la skill

Scrivi questo comando nel Terminale (sostituisci il percorso se hai salvato il file da un'altra parte):

```bash
claude skill install ~/Downloads/zipchat-sentiment-report.skill
```

Se tutto va bene, vedrai una conferma tipo:
```
✅ Skill "zipchat-sentiment-report" installata con successo
```

### Passo 4 — Verifica

Apri Claude Code e scrivi:

```
/skills
```

Dovresti vedere `zipchat-sentiment-report` nella lista.

---

## Configurazione

Ti servono due valori dalla dashboard Zipchat:

| Valore | Dove trovarlo |
|--------|--------------|
| **API Key** | Dashboard → Settings → Integrations → Backend API |
| **Chat ID** | L'ID numerico visibile nell'URL della dashboard o nella stessa pagina Settings |

Puoi fornirli in due modi:

### Opzione A — Variabili d'ambiente (consigliato)

Aggiungi queste righe al tuo profilo shell (`~/.zshrc` su Mac, `~/.bashrc` su Linux):

```bash
export ZIPCHAT_API_KEY="zc-la-tua-api-key"
export ZIPCHAT_CHAT_ID="1234"
```

Poi riavvia il Terminale. Claude le leggerà automaticamente ad ogni sessione.

### Opzione B — A ogni sessione

Se non hai impostato le variabili d'ambiente, Claude ti chiederà API key e Chat ID all'inizio di ogni conversazione prima di fare il fetch.

---

## Esempi d'uso

```
Fammi il report Zipchat dell'ultima settimana
```

```
Analizza le conversazioni Zipchat di maggio 2026
```

```
Com'è andato il chatbot dal 1 al 15 maggio?
```

```
Cosa chiedono i clienti? Analizza gli ultimi 30 giorni
```

```
Mostrami il sentiment delle chat di questa settimana
```

---

## Privacy

- Le credenziali **non vengono mai salvate in file** dalla skill
- I dati delle conversazioni vengono scaricati in tempo reale, elaborati in memoria e i file temporanei vengono eliminati dopo la produzione del report
- Nessun dato viene inviato a terze parti: solo all'API Zipchat e alla finestra di contesto di Claude

---

## Risoluzione problemi

**Errore `HTTP 403`**
L'API key non è valida o è scaduta. Rigeneratela dalla dashboard Zipchat.

**0 conversazioni trovate**
Controlla che il periodo sia corretto e che nel tuo account esistano conversazioni in quelle date. Verifica anche che il Chat ID sia quello giusto.

**La skill non appare dopo l'installazione**
Riprova il comando di installazione con il percorso corretto. Riavvia Claude Code se necessario.

**Il fetch è lento**
Normale per periodi lunghi. Ogni conversazione richiede una chiamata API separata. Per un mese di dati, aspetta 5–15 minuti a seconda del volume.

---

## Come funziona internamente

```
zipchat-sentiment-report/
├── SKILL.md                    ← Istruzioni che Claude legge e segue
└── scripts/
    └── fetch_conversations.py  ← Script Python che chiama l'API Zipchat
```

Lo script `fetch_conversations.py` usa solo la libreria standard di Python — nessuna dipendenza esterna da installare. Usa un header `User-Agent` browser-like perché l'API Zipchat è protetta da Cloudflare, che blocca l'user agent Python di default.

---

## Contribuire

Pull request benvenute. Se trovi un bug o vuoi aggiungere una funzionalità, apri prima una issue.

## Licenza

MIT
