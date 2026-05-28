# zipchat-sentiment-report — Skill per Claude Code

Una skill per Claude Code che genera report di analisi del sentiment dalle conversazioni del tuo account [Zipchat](https://zipchat.ai).

Funziona con **qualsiasi account Zipchat**. Installa la skill, fornisci la tua API key e il Chat ID, e chiedi a Claude in linguaggio naturale — nessun comando da ricordare.

**🇬🇧 [Read the English instructions →](README.md)**

---

## Cosa fa

Chiedi a Claude cose come:

> *"Fammi il report Zipchat dell'ultima settimana"*
> *"Analizza le conversazioni di maggio 2026"*
> *"Cosa chiedevano i clienti tra il 1 e il 15 maggio?"*
> *"Com'è andato il chatbot questo mese?"*

Claude farà automaticamente:
1. Connessione al tuo account Zipchat via Backend API
2. Fetch di tutte le conversazioni nel periodo richiesto
3. Analisi del sentiment di ogni conversazione
4. Report strutturato direttamente nella chat — senza Excel, senza copia-incolla

---

## Requisiti

Prima di installare, assicurati di avere:

- **Claude Code** installato ([scaricalo qui](https://claude.ai/download))
- Un **account Claude** con accesso a Claude Code
- **Python 3.6+** — già presente su Mac; verifica con `python3 --version` nel Terminale
- Un **account Zipchat** con Backend API abilitata

---

## Installazione passo per passo

### Passo 1 — Scarica il file della skill

Vai alla [release più recente](https://github.com/Koodit/claude-skill-zipchat/releases/latest) e scarica `zipchat-sentiment-report.skill` dalla sezione **Assets**.

- Clicca sul nome del file
- Clicca **Download** (o premi `D` sulla tastiera)

Salvalo dove vuoi sul tuo computer (es. nella cartella Download o sul Desktop).

### Passo 2 — Apri il Terminale

**Su Mac:**
- Premi `Cmd + Spazio` per aprire Spotlight
- Scrivi `Terminale` e premi Invio

**Su Windows:**
- Premi `Win + R`
- Scrivi `cmd` e premi Invio

### Passo 3 — Installa la skill

Nel Terminale, scrivi questo comando e premi Invio:

```bash
claude skill install ~/Downloads/zipchat-sentiment-report.skill
```

> Se hai salvato il file altrove, sostituisci il percorso. Esempi:
> - Desktop Mac: `~/Desktop/zipchat-sentiment-report.skill`
> - Percorso completo: `/Users/nome/Documents/zipchat-sentiment-report.skill`

Se tutto va bene, vedrai:
```
✅ Skill "zipchat-sentiment-report" installata con successo
```

### Passo 4 — Verifica l'installazione

Apri Claude Code e scrivi:

```
/skills
```

Dovresti vedere `zipchat-sentiment-report` nella lista delle skill disponibili.

---

## Configurazione

Ti servono due valori dalla dashboard Zipchat:

| Valore | Dove trovarlo |
|--------|--------------|
| **API Key** | Dashboard → Settings → Integrations → Backend API |
| **Chat ID** | L'ID numerico visibile nell'URL della dashboard o nella stessa pagina Settings |

### Opzione A — Variabili d'ambiente (consigliato per uso regolare)

Aggiungi al tuo profilo shell (`~/.zshrc` su Mac, `~/.bashrc` su Linux):

```bash
export ZIPCHAT_API_KEY="zc-la-tua-api-key"
export ZIPCHAT_CHAT_ID="1234"
```

Riavvia il Terminale. Claude le leggerà automaticamente ad ogni sessione.

### Opzione B — A ogni sessione

Se non hai impostato le variabili d'ambiente, Claude ti chiederà API key e Chat ID all'inizio di ogni conversazione, prima di fare il fetch.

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

Puoi usare il linguaggio naturale per le date — Claude capisce "ultima settimana", "ultimo mese", "marzo 2026" e intervalli di date precisi.

---

## Cosa trovi nel report

### 1. Distribuzione del sentiment
Una tabella riassuntiva che mostra quante conversazioni sono state Positive, Neutre o Negative nel periodo scelto — con le percentuali.

### 2. Analisi per conversazione
Una tabella dettagliata con ogni singola conversazione: data, numero di messaggi, se è stata escalata a un operatore umano, il sentiment assegnato, il topic principale e una nota sintetica su cosa è successo.

### 3. Conversazioni escalate
Elenco delle conversazioni che il bot ha passato a un operatore umano, con il motivo di ogni escalation. Le escalation non sono automaticamente negative — spesso riflettono casi gestiti bene.

### 4. Topic principali
Classifica degli argomenti più discussi dai clienti nel periodo (es. "info prodotto", "resi", "problemi tecnici", "guide taglie").

### 5. Prodotti e temi ricorrenti
Questo è uno dei punti più utili del report: Claude raggruppa automaticamente le conversazioni di clienti diversi che parlano dello stesso prodotto o problema. Se, ad esempio, tre persone nella stessa settimana hanno chiesto dello stesso articolo esaurito, appariranno insieme così puoi vedere il pattern immediatamente.

### 6. Insight chiave
- **Punti di attenzione:** problemi strutturali da risolvere (es. checkout rotto su mobile, sconto non applicato)
- **Punti di forza:** cosa funziona bene e vale la pena preservare (es. qualità consulenza taglie, gestione escalation)

---

## Privacy

- Le credenziali **non vengono mai scritte su file** dalla skill
- I dati delle conversazioni vengono scaricati in tempo reale, elaborati in memoria e i file temporanei vengono eliminati dopo la produzione del report
- Nessun dato viene inviato a terze parti: solo all'API Zipchat e alla finestra di contesto di Claude

---

## Domande frequenti

**Il report ci mette molto?**
Dipende dal numero di conversazioni. Una settimana tipica (20–50 conversazioni) impiega circa 3–5 minuti. Un mese intero può richiedere 8–15 minuti.

**Posso scegliere date qualsiasi?**
Sì. Usa il linguaggio naturale ("ultima settimana", "marzo 2026", "dal 1 al 15 maggio") oppure date precise. Claude le converte in automatico.

**Il report viene salvato da qualche parte?**
No — appare direttamente nella chat con Claude. Per salvarlo, seleziona il testo e incollalo in un documento Word, Google Docs o Notion.

**Vedo un errore `HTTP 403`**
L'API key non è valida o è scaduta. Rigenerala dalla dashboard Zipchat (Settings → Integrations → Backend API).

**0 conversazioni trovate**
Controlla che il periodo sia corretto e che nel tuo account esistano conversazioni in quelle date. Verifica anche che il Chat ID sia quello giusto.

**La skill non appare nella lista dopo l'installazione**
Riprova il comando di installazione con il percorso corretto. Riavvia Claude Code se necessario.

---

## Come funziona internamente

```
zipchat-sentiment-report/
├── SKILL.md                    ← Istruzioni che Claude legge e segue
└── scripts/
    └── fetch_conversations.py  ← Script Python che chiama l'API Zipchat
```

`fetch_conversations.py` usa solo la libreria standard di Python — nessun pacchetto esterno da installare. Usa un header `User-Agent` browser-like perché l'API Zipchat è protetta da Cloudflare, che blocca l'user agent Python di default.

---

## Contribuire

Pull request benvenute. Se trovi un bug o vuoi aggiungere una funzionalità, apri prima una issue per discuterne.

## Licenza

MIT
