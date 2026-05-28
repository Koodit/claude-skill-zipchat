# zipchat-sentiment-report — Claude Code Skill

A Claude Code skill that generates sentiment analysis reports from your [Zipchat](https://zipchat.ai) conversations.

Works with **any Zipchat account**. Just install the skill, provide your API key and Chat ID, and ask Claude in plain language.

**🇮🇹 [Leggi le istruzioni in italiano →](README.it.md)**

---

## What it does

Ask Claude things like:

> *"Generate a Zipchat report for last week"*
> *"Analyze our chat conversations from May 2026"*
> *"What were customers asking about between May 1 and May 15?"*

Claude will:
1. Connect to your Zipchat account via the Backend API
2. Fetch all conversations in the requested period
3. Analyze the sentiment of each conversation
4. Produce a structured report directly in the chat

---

## Report contents

- **Sentiment distribution** — how many conversations were Positive / Neutral / Negative and why
- **Conversation breakdown** — a table with every conversation: date, message count, escalation flag, sentiment, topic, one-line summary
- **Escalated conversations** — list of conversations handed off to a human agent, with reason
- **Top topics** — ranked list of what customers talked about most
- **Recurring products / themes** — conversations from different customers about the same product or issue, grouped automatically
- **Key insights** — concrete, actionable takeaways: what to fix and what's working well

---

## Requirements

- [Claude Code](https://claude.ai/download) installed
- A Claude account
- Python 3.6+ (comes pre-installed on macOS; check with `python3 --version`)
- A Zipchat account with Backend API access

---

## Installation

### 1. Download the skill file

Go to the [latest release](https://github.com/Koodit/claude-skill-zipchat/releases/latest) and download `zipchat-sentiment-report.skill`.

### 2. Install

```bash
claude skill install ~/Downloads/zipchat-sentiment-report.skill
```

### 3. Verify

Open Claude Code and run:

```
/skills
```

You should see `zipchat-sentiment-report` in the list.

---

## Configuration

You need two values from your Zipchat dashboard:

| Value | Where to find it |
|-------|-----------------|
| **API Key** | Dashboard → Settings → Integrations → Backend API |
| **Chat ID** | The numeric ID visible in the dashboard URL or the same settings page |

You can provide these in two ways:

### Option A — Environment variables (recommended)

Add to your shell profile (`~/.zshrc`, `~/.bashrc`, etc.):

```bash
export ZIPCHAT_API_KEY="zc-your-key-here"
export ZIPCHAT_CHAT_ID="1234"
```

Then restart your terminal. Claude will pick them up automatically.

### Option B — Per-session

Just start a conversation. If the environment variables are not set, Claude will ask you for the API key and Chat ID before fetching data.

---

## Usage examples

```
Generate a Zipchat report for last week
```

```
Analyze Zipchat conversations from May 2026
```

```
How did the chatbot perform between May 1 and May 15?
```

```
What are customers asking about? Analyze the last 30 days
```

```
Show me the sentiment report for this week
```

---

## Privacy

- Credentials are **never stored in files** by the skill
- Conversation data is fetched live, processed in memory, and temp files are deleted after the report is produced
- No data is sent anywhere other than the Zipchat API and Claude's own context window

---

## Troubleshooting

**`HTTP 403` error**
The API key is invalid or expired. Regenerate it in the Zipchat dashboard.

**0 conversations found**
Check that the date range is correct and that conversations exist in that period. Also verify the Chat ID matches your chat.

**Skill not found after install**
Re-run the install command with the correct file path. Restart Claude Code if needed.

**Slow fetch**
Normal for large date ranges. Each conversation requires a separate API call. For one month of data, expect 5–15 minutes depending on volume.

---

## How it works

```
zipchat-sentiment-report/
├── SKILL.md                    ← Instructions Claude reads and follows
└── scripts/
    └── fetch_conversations.py  ← Python script that calls the Zipchat API
```

The `fetch_conversations.py` script uses Python's standard library only — no dependencies to install. It sets a browser-like `User-Agent` header because the Zipchat API sits behind Cloudflare, which blocks the default Python user agent.

---

## Contributing

Pull requests welcome. If you find a bug or want to add a feature, open an issue first to discuss.

## License

MIT
