# ai-wrapped

**Your year with AI, as a story you tap through.** ai-wrapped turns your Claude, ChatGPT or Gemini chat-history export into **OBROLAN**, a run of dark, glowing recap slides: when you first chatted, how many hours you spent (estimated), your top topics and projects, your longest chat, your rhythm, the words you typed most, and a persona. It ends with a summary card you save as a 1080×1920 PNG poster for Instagram or WhatsApp Story.

[Bahasa Indonesia](README.id.md)

![Five OBROLAN slides on a phone screen: cover, minutes, topics, rhythm, and the 1080×1920 summary card](docs/demo.jpg)

- **Private.** Everything runs on your computer, with no account, upload or telemetry. Your export never leaves your machine.
- **Works without AI.** A small Python script does all the counting and builds the page.
- **Better with AI.** Any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot, OpenCode, ...) can add human topic names, a persona and one line per page. The agent only reads your chat **titles** and numbers, never your messages. (Gemini My Activity has no titles, so there a "title" is the first line of each chat's first prompt, up to 60 characters.)
- **Several sources at once.** Pass Claude and ChatGPT exports together to get one combined recap.

**Demo:** open [`examples/ai-wrapped.html`](examples/ai-wrapped.html) (Indonesian, with AI narrative) or [`examples/ai-wrapped.en.html`](examples/ai-wrapped.en.html) (English, anonymous, no AI). Download the file and open it in a browser. Both are built from a made-up export.

## 1. Get your export

| Source | How |
|---|---|
| **Claude** | claude.ai → Settings → Privacy → **Export data** (web or desktop app). The email link expires after 24 hours. Large accounts get several zip files; use all of them. |
| **ChatGPT** | Settings → Data controls → **Export data**. It can take up to 7 days. Use the whole zip. |
| **Gemini in Google Workspace** | [Google Takeout](https://takeout.google.com) → select **Gemini in Workspace**. Your admin may need to allow it. |
| **Gemini (personal)** | [Google Takeout](https://takeout.google.com) → select **My Activity** → **Gemini Apps**, JSON format. It has no chat grouping, so prompts less than 30 minutes apart are grouped into one estimated "chat". |

You don't need to unzip anything. A zip, a folder or a single `.json` file all work. Claude's memory export isn't supported yet.

## 2a. With an AI agent (recommended)

Install the skill with the [`skills`](https://github.com/vercel-labs/skills) CLI (Node 22+):

```
npx skills add RiskiManik/ai-wrapped
```

It asks which agents to install for. Add `-g` to install it for all your projects. The `skills` CLI sends anonymous usage telemetry by default; set `DISABLE_TELEMETRY=1` before the command to turn that off.

**Manual install:** copy the folder `skills/ai-wrapped` from this repo into your agent's skills folder:

| Agent | Project folder | User folder (all projects) |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex, Gemini CLI, GitHub Copilot, OpenCode, Amp, Goose, Cursor, Windsurf | `.agents/skills/` | `~/.agents/skills/` |

```
git clone https://github.com/RiskiManik/ai-wrapped
mkdir -p ~/.claude/skills && cp -r ai-wrapped/skills/ai-wrapped ~/.claude/skills/     # or ~/.agents/skills/
```

Then ask your agent something like:

> Make my 2026 AI Wrapped from ~/Downloads/claude-export.zip. Put "Sari" on the cover, I'm in UTC+7, English please.

The agent runs the script, groups your chats into topics, writes the captions, checks for sensitive topics (health, money, relationships, ...) and asks before showing any, then gives you the HTML file.

The captions are warm by default. Ask for a roast if you want them sarcastic: the agent then teases your habits harder (the same follow-up typed forty times, a chapter revised for months) but still leaves sensitive topics alone.

**Agent without skill support?** Paste this:

> Download https://github.com/RiskiManik/ai-wrapped, read `skills/ai-wrapped/SKILL.md` and follow it exactly to build my yearly AI recap from `<path to my export>`. Never open my export directly: only read the `titles.json` and `stats.json` files the script writes.

## 2b. Without AI

You need Python 3.8 or newer and nothing else. On Windows, type `py -3` where the examples say `python3`.

```
git clone https://github.com/RiskiManik/ai-wrapped
cd ai-wrapped
python3 skills/ai-wrapped/scripts/wrapped.py ~/Downloads/claude-export.zip --year 2026 --tz +07:00 --lang en --name "Sari" --out ai-wrapped.html
```

| Option | Meaning |
|---|---|
| `EXPORT ...` | one or more zips, folders or `.json` files; mixing sources merges them |
| `--year 2026` | the year to recap (default: this year) |
| `--tz +07:00` | your UTC offset, so hours are right (default: this computer's) |
| `--lang id` / `--lang en` | page language (default: Indonesian) |
| `--name "Sari"` | name on the cover |
| `--anon` | no name and no chat titles anywhere |
| `--exclude-words a,b` | leave these words out of "words you typed most" |
| `--out file.html` | where to write the page |
| `--titles-out`, `--stats-out`, `--narrative` | the AI layer's files; see [the schema](skills/ai-wrapped/references/schema.md) |

The script prints one line of totals and never prints your messages.

## 3. Share it

Open `ai-wrapped.html` in a browser, then tap (or use the arrow keys) to turn the pages. The last page is the poster:

- **Save PNG** downloads the 1080×1920 poster.
- **Share** opens your phone's share sheet. On a laptop it downloads the PNG instead; send that to your phone and post it from there.
- **All slides** saves every slide as its own PNG (1080 wide), with chat titles blurred out. It loads a small library from cdn.jsdelivr.net the first time, so it needs an internet connection.

**Share the PNGs, not the HTML.** The HTML file shows your chat titles. The PNGs never do.

## How the numbers work

- **Minutes are an estimate.** Within each chat, gaps of up to 30 minutes between messages count as time together; a longer gap starts a new session, and each session counts at least one minute. The page always labels this number as an estimate.
- **Topics without AI** come from keywords in your chat titles. With an agent, they're real groups ("Thesis", "Coffee shop"), but every count is still recomputed from your data.
- **Words** count only what *you* typed, without pasted code, links, numbers and common filler words.

Details: [`skills/ai-wrapped/references/schema.md`](skills/ai-wrapped/references/schema.md).

## Contributing

New chat sources, translations and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please never share a real export in an issue, not even your own.

## License

[MIT](LICENSE)
