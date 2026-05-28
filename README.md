# zipchat-sentiment-report — Claude Code Skill

A Claude Code skill that generates sentiment analysis reports from your [Zipchat](https://zipchat.ai) conversations.

Works with **any Zipchat account**. Install the skill, provide your API key and Chat ID, and ask Claude in plain language — no commands to remember.

**🇮🇹 [Leggi le istruzioni in italiano →](README.it.md)**

---

## What it does

Ask Claude things like:

> *"Generate a Zipchat report for last week"*
> *"Analyze our chat conversations from May 2026"*
> *"What were customers asking about between May 1 and May 15?"*
> *"How did the chatbot perform this month?"*

Claude will:
1. Connect to your Zipchat account via the Backend API
2. Fetch all conversations in the requested period
3. Analyze the sentiment of each conversation
4. Produce a structured report directly in the chat — no Excel, no copy-paste

---

## Requirements

Before installing, make sure you have:

- **Claude Code** installed ([download here](https://claude.ai/download))
- A **Claude account** with access to Claude Code
- **Python 3.6+** — pre-installed on macOS; check with `python3 --version` in the terminal
- A **Zipchat account** with Backend API access enabled

---

## Installation

### Step 1 — Download the skill file

Go to the [latest release](https://github.com/Koodit/claude-skill-zipchat/releases/latest) and download `zipchat-sentiment-report.skill` from the **Assets** section.

Save it anywhere on your computer (e.g. Downloads or Desktop).

### Step 2 — Open a terminal

**macOS:** Press `Cmd + Space`, type `Terminal`, press Enter.

**Windows:** Press `Win + R`, type `cmd`, press Enter.

### Step 3 — Install

Run this command (adjust the path if you saved the file somewhere other than Downloads):

```bash
claude skill install ~/Downloads/zipchat-sentiment-report.skill
```

On success you'll see:
```
✅ Skill "zipchat-sentiment-report" installed successfully
```

> **macOS tip:** if you saved the file on the Desktop, use `~/Desktop/zipchat-sentiment-report.skill` instead.

### Step 4 — Verify

Open Claude Code and type:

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

### Option A — Environment variables (recommended for regular use)

Add to your shell profile (`~/.zshrc` on macOS, `~/.bashrc` on Linux):

```bash
export ZIPCHAT_API_KEY="zc-your-key-here"
export ZIPCHAT_CHAT_ID="1234"
```

Restart the terminal. Claude will pick them up automatically every session.

### Option B — Per session

If environment variables are not set, Claude will ask for your API key and Chat ID at the start of each conversation before fetching data.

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
Show me the sentiment for this week's chats
```

You can use natural language for dates — Claude understands "last week", "last month", "March 2026", and specific date ranges.

---

## What's in the report

### 1. Sentiment distribution
A summary table showing how many conversations were Positive, Neutral, or Negative in the selected period — with percentages.

### 2. Conversation breakdown
A detailed table with every conversation: date, message count, whether it was escalated to a human agent, the assigned sentiment, the main topic, and a one-line summary of what happened.

### 3. Escalated conversations
List of conversations that the bot handed off to a human agent, with the reason for each escalation. Escalations are not automatically negative — often they reflect well-handled edge cases.

### 4. Top topics
Ranked list of what customers talked about most (e.g. "product info", "returns", "technical issues", "size guidance").

### 5. Recurring products / themes
This is one of the most valuable sections: Claude automatically groups conversations from different customers that discuss the same product or problem. For example, if three people in one week asked about the same out-of-stock item, they'll appear together here so you can spot the pattern immediately.

### 6. Key insights
- **Watch out:** structural issues to fix (e.g. broken checkout on mobile, discount not applied)
- **What's working:** strengths to preserve (e.g. size guidance quality, escalation handling)

---

## Privacy

- Credentials are **never written to files** by the skill
- Conversation data is fetched live, processed in memory, and temp files are deleted after the report is produced
- No data is sent anywhere other than the Zipchat API and Claude's own context window

---

## FAQ

**How long does the report take?**
Depends on the number of conversations. A typical week (20–50 conversations) takes about 3–5 minutes. A full month can take 8–15 minutes.

**Can I choose any date range?**
Yes. Use natural language ("last week", "March 2026", "from May 1 to May 15") or precise dates. Claude converts them automatically.

**Is the report saved anywhere?**
No — it appears directly in the Claude chat window. To save it, select the text and paste it into a Word document, Google Doc, or Notion page.

**I see `HTTP 403`**
The API key is invalid or expired. Regenerate it in the Zipchat dashboard (Settings → Integrations → Backend API).

**0 conversations found**
Check that the date range is correct and that conversations exist for that period. Also verify the Chat ID is right.

**Skill not in the list after install**
Re-run the install command with the correct file path. Restart Claude Code if needed.

---

## How it works internally

```
zipchat-sentiment-report/
├── SKILL.md                    ← Instructions Claude reads and follows
└── scripts/
    └── fetch_conversations.py  ← Python script that calls the Zipchat API
```

`fetch_conversations.py` uses Python's standard library only — no external packages to install. It sets a browser-like `User-Agent` header because the Zipchat API sits behind Cloudflare, which blocks the default Python user agent.

---

## Contributing

Pull requests welcome. If you find a bug or want to add a feature, open an issue first to discuss.

## License

MIT
