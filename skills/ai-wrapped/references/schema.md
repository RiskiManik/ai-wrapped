# Data schemas

Three JSON files connect the CLI, an optional AI agent, and the template. They hold numbers, labels and chat titles, never full messages. For `gemini-activity` (Gemini My Activity has no chat titles) a title is the first line of the first prompt, cut to 60 characters.

```
export(s) ──wrapped.py──► stats.json  ──► ai-wrapped.html
                    └───► titles.json ──agent──► narrative.json ──wrapped.py --narrative──┘
```

## `stats.json` (`ai-wrapped/stats@1`)

Written with `--stats-out`, and always embedded in the HTML.

| Field | Type | Notes |
|---|---|---|
| `schema` | string | `ai-wrapped/stats@1` |
| `generated_at` | string | ISO-8601 UTC |
| `year` | int | local calendar year from `--year` |
| `tz` | string | offset used for every local time, e.g. `+07:00` |
| `lang` | `id` \| `en` | UI language |
| `sources[]` | `{name, conversations}` | `claude`, `chatgpt`, `gemini-workspace`, `gemini-activity` |
| `user` | `{display_name: string\|null, anonymous: bool}` | `--anon` forces `display_name` to null |
| `totals` | object | `conversations`, `messages_user`, `messages_ai`, `words_user`, `words_ai`, `active_days`, `minutes_est`, `minutes_method` |
| `first_chat` | `{id, title, date, time}` \| null | earliest user message of the year |
| `longest` | `{id, title, messages, words, date}` \| null | most messages (ties: most words) |
| `late_night` | `{id, title, date, time}` \| null | latest user message between 00:00 and 04:59 |
| `rhythm` | object | `fav_hour` (0–23), `busiest_weekday` (0 = Monday), `busiest_month` (0 = January); each is null when there's no data. `longest_streak {days, start, end}`, plus `by_hour[24]`, `by_weekday[7]` and `by_month[12]`, all counting user messages |
| `topics[]` | `{label, count, share}` | top 5. Without AI: title keywords, count = conversations whose title contains the keyword |
| `projects[]` | `{label, count}` | top 5. Empty when the source has no projects |
| `top_words[]` | `{word, count}` | top 10 from **user** messages. Pasted code (```` ``` ```` blocks and `` `inline` ``), URLs, emails, numbers, words under 3 letters, ID/EN stopwords (including common code keywords and generic verbs like "membuat"/"fix") and `--exclude-words` are removed |
| `persona` | `{id, source, title?, blurb?}` | `source: "rules"` has `id` only, and the template takes the text from i18n. `source: "ai"` adds `title` and `blurb` from narrative.json |
| `lines` | object | per-slide sentences from narrative.json (empty without AI) |

Titles are `null` when `--anon` is used or the id is in `narrative.hide_ids`. **The template never puts titles on a PNG**: not on the poster, and the "all slides" export blurs out every title card.

### `minutes_est`: method `sessions-v1`

Messages of a conversation are sorted by time. A gap of 30 minutes or less counts as active time. A longer gap starts a new session. Each session counts at least 1 minute. The result is an **estimate** and the UI must label it that way.

### Persona rules (no AI)

The first matching rule wins:
1. At least 30% of user messages fall between 22:00 and 04:59 → `night-owl`.
2. At least 40% fall on Saturday or Sunday → `weekend-warrior`.
3. User messages average 60 words or more → `storyteller`.
4. Conversations average 20 messages or more → `deep-diver`.
5. Otherwise → `explorer`.

## `titles.json` (`ai-wrapped/titles@1`)

Written with `--titles-out`. This is everything an agent needs, and it contains no full messages (see the `gemini-activity` note above).

```json
{ "schema": "ai-wrapped/titles@1", "year": 2026,
  "conversations": [{ "id": "…", "title": "…", "date": "2026-01-02", "messages": 12,
                      "source": "claude", "project": null }] }
```

## `narrative.json` (`ai-wrapped/narrative@1`)

Written by an agent and passed with `--narrative`. Every field is optional. Invalid parts are ignored with a warning, and the rest is still used.

```json
{
  "schema": "ai-wrapped/narrative@1",
  "topics":   [{ "label": "Coding", "ids": ["…", "…"] }],
  "projects": [{ "label": "Thesis", "ids": ["…"] }],
  "persona":  { "title": "The Night Debugger", "blurb": "…" },
  "lines":    { "cover": "…", "first_chat": "…", "minutes": "…", "topics": "…", "projects": "…",
                "longest": "…", "rhythm": "…", "words": "…", "persona": "…", "poster": "…", "late_night": "…" },
  "hide_ids": ["…"],
  "sensitive_reviewed": true
}
```

| Rule | Why |
|---|---|
| `count`/`share` are recomputed from `ids`; unknown ids are dropped, and groups with no known ids are removed | numbers always come from the user's data |
| labels are cut to 40 characters, `lines.*` and `persona.blurb` to 140; a warning when one of the top 3 topic labels is over 20 | text must fit a 390 px screen; the poster lists the top 3 topics in a narrow column |
| only the `lines` keys above are accepted | each key maps to one slide |
| a line, persona or label with a control character (e.g. `\x01`, a newline) is ignored | it renders as nothing; `\x01` is what a non-raw Python `"\1"` writes |
| `hide_ids` blanks titles of those conversations | sensitive topics stay off the page |
| `sensitive_reviewed` is informational | the agent confirms it applied the privacy rules |

## Template behaviour

`assets/template.html` reads only the embedded `stats` and `i18n`. A slide is skipped when its data is missing (`first_chat`, `longest` or `late_night` is null, `topics`/`projects`/`top_words` is empty, `rhythm.fav_hour` is null, or fewer than two months have messages), and the slide count (`n/total`) renumbers so there are no gaps. `lines.<key>` replaces the slide's default sentence. Chat titles appear only on story slides in the HTML, never on the PNG poster or the exported slide PNGs. Lines and persona should not quote titles either, because they do show on the exported slides.

The URL hash `#p=N` opens page N (1-based). Adding `&still` turns off motion, which is useful for screenshots. Example: `ai-wrapped.html#p=4&still`.
