# Phase 0 research: ai-wrapped

Research date: 2026-12-03. Sources are primary (official docs, specs, first-party help centers, official repos) unless marked otherwise.

Evidence tags used below:
- **[P]**: primary source, page fetched and read
- **[S]**: secondary source (community parser or blog), page fetched and read
- **[snippet]**: seen only in search-result summaries; not read in full. Treat as unverified.

---

## Implications for ai-wrapped (decisions)

1. **Skill folder and name.** Use `skills/ai-wrapped/SKILL.md` with `name: ai-wrapped`. The spec requires `name` to match the parent folder ([P] [spec](https://agentskills.io/specification)). VS Code drops a skill with an invalid name without any error ([P] [VS Code reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)).
2. **Frontmatter.** Use only spec fields: `name`, `description` (≤1024 chars), `license: MIT`, and optionally `compatibility` (≤500 chars, e.g. "Requires Python 3.8+; no network needed"). Avoid Claude-only fields. Claude Code ignores unknown fields, but other agents may not ([P] [Claude Code skills](https://code.claude.com/docs/en/skills)).
3. **Put the trigger first in the description.** Start it with what the skill does and when to use it: "AI Wrapped", "yearly recap", "Claude/ChatGPT/Gemini export". Claude Code truncates `description`+`when_to_use` at 1,536 chars in the listing ([P] [Claude Code skills](https://code.claude.com/docs/en/skills)). Codex shortens descriptions when the skill list exceeds ~2% of context ([P] [Codex skills](https://learn.chatgpt.com/docs/build-skills)).
4. **Size.** Keep `SKILL.md` under 500 lines and under ~5,000 tokens. Put schemas (`stats.json`, `narrative.json`) in `references/` and keep file references one level deep ([P] [spec](https://agentskills.io/specification)). The CLI goes in `scripts/` and the template and i18n in `assets/`. This matches the spec's optional dirs.
5. **Repo layout for `npx skills`.** `skills/<name>/SKILL.md` is a standard discovery container. Do **not** put a `SKILL.md` at the repo root, because a root `SKILL.md` makes the root itself the skill ([P] [creating-skills.md](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md)).
6. **README install commands** ([P] [commands.md](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)):
   ```bash
   npx skills add RiskiManik/ai-wrapped                               # interactive: pick agents
   npx skills add RiskiManik/ai-wrapped --skill ai-wrapped -a claude-code -a codex
   npx skills add RiskiManik/ai-wrapped -g                            # user-level, all projects
   npx skills add https://github.com/RiskiManik/ai-wrapped/tree/main/skills/ai-wrapped
   ```
   Also document a manual install: copy `skills/ai-wrapped/` into the agent's skills dir (table in §2).
7. **Telemetry warning.** The `skills` CLI sends telemetry by default. You can disable it with `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` ([P] [README](https://github.com/vercel-labs/skills)). Given our no-telemetry principle, the README should say this next to the install command.
8. **Claude Code does not read `.agents/skills/`.** Its docs list only `.claude/skills/` and `~/.claude/skills/` ([P] [Claude Code skills](https://code.claude.com/docs/en/skills)). `npx skills` handles this with per-agent symlinks or copies. A manual install needs both `.agents/skills/` (Codex, Gemini CLI, Copilot, OpenCode, Amp, Goose, Cursor) and `.claude/skills/`.
9. **AGENTS.md and CLAUDE.md.** Make `AGENTS.md` the source of truth. Use a `CLAUDE.md` whose first line is `@AGENTS.md`, not a symlink. Claude Code reads `AGENTS.md` directly only when no `CLAUDE.md` exists, and symlinks break on Windows clones ([P] [Claude Code memory](https://code.claude.com/docs/en/memory)). Keep AGENTS.md small: Codex caps combined instruction files at 32 KiB by default ([P] [Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)), and Claude Code recommends <200 lines.
10. **Parser rules (from §5–§7):**
    - **Input.** Accept a `.zip`, a zip without an extension, an extracted folder, **several zips** (Claude splits large exports), and nested zips (ChatGPT Privacy Portal [S]).
    - **Claude.** Treat `text` as the primary message field and `content[]` as optional. Sort messages by `created_at`. If `parent_message_uuid`/`current_leaf_message_uuid` exist, walk the active branch. Otherwise keep every message.
    - **ChatGPT.** Read `conversations.json` *or* `conversations-NNN.json` shards. Walk `current_node` → `parent` → root and reverse. Skip `system`/`tool` roles and non-text content types defensively.
    - **Gemini.** The format is not officially documented (see §7). Infer it from the sample in Phase 2 by inspecting structure only and never printing content.
    - **Timestamps.** Claude timestamps are ISO-8601 UTC strings. ChatGPT timestamps are Unix epoch floats in seconds. Convert everything to aware UTC datetimes, then apply `--tz`.
11. **Memory risk.** Exports can be very large. One project issue mentions Claude exports over 500 MB ([snippet] [ironclaw #150](https://github.com/nearai/ironclaw/issues/150)). `json.load` on such a file is heavy but workable. Note it as a risk in PLAN.md and consider per-shard processing.

---

## 1. Agent Skills specification (agentskills.io)

Source: [P] https://agentskills.io/specification

**Directory:** A skill is a folder containing at minimum `SKILL.md`. Optional dirs are `scripts/` (executable code), `references/` (docs loaded on demand, e.g. `REFERENCE.md`), and `assets/` (templates, images, data files). Any other files are allowed.

**Frontmatter** (YAML between `---` lines, followed by Markdown):

| Field | Required | Constraints |
|---|---|---|
| `name` | yes | 1–64 chars; only `a-z`, `0-9`, `-`; no leading or trailing hyphen; no `--`; **must match the parent directory name** |
| `description` | yes | 1–1024 chars; say what it does **and when to use it**; include keywords |
| `license` | no | short license name or bundled license file |
| `compatibility` | no | 1–500 chars; environment requirements; "most skills do not need" it |
| `metadata` | no | map of string → string (e.g. `author`, `version`) |
| `allowed-tools` | no | space-separated pre-approved tools; **experimental**, support varies |

**Body:** No format rules. The spec recommends step-by-step instructions, input/output examples, and edge cases.

**Progressive disclosure:** Loading happens in three stages:
1. Metadata (`name`+`description`, ~100 tokens) loads at startup for every skill.
2. The `SKILL.md` body (<5,000 tokens recommended) loads on activation.
3. Resources load only when needed.

"Keep your main `SKILL.md` under 500 lines." Use relative paths from the skill root, and keep references one level deep.

**Validator:** `skills-ref validate ./my-skill` checks frontmatter and naming ([P] [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref)). It is a Python package installed with `pip install -e .`/`uv sync` from the repo. The README says it is "intended for demonstration purposes only".

**Agent-specific extensions (not in spec):**
- Claude Code adds `when_to_use`, `argument-hint`, `disable-model-invocation`, `user-invocable`, `model`, `context: fork`, `paths`, and others. It ignores unknown fields ([P] [Claude Code skills](https://code.claude.com/docs/en/skills)).
- VS Code supports `argument-hint`, `user-invocable`, `disable-model-invocation`, and `context` ([P] [VS Code reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)).
- Codex reads an optional `agents/openai.yaml` for UI metadata and invocation policy ([P] [Codex skills](https://learn.chatgpt.com/docs/build-skills)).

## 2. Skill install paths per agent

From first-party docs. The `npx skills` column gives the dir that the `skills` CLI writes to ([P] [docs/agents.md](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)), for comparison.

| Agent | Project path(s) | User path(s) | `npx skills` writes (project / global) | Source |
|---|---|---|---|---|
| Claude Code | `.claude/skills/` (cwd and parents up to repo root; nested subdirs load on demand) | `~/.claude/skills/` | `.claude/skills/` / `~/.claude/skills/` | [P] [docs](https://code.claude.com/docs/en/skills) |
| OpenAI Codex | `.agents/skills/` (cwd up to repo root) | `~/.agents/skills/`; admin `/etc/codex/skills` | `.agents/skills/` / `~/.agents/skills/` | [P] [docs](https://learn.chatgpt.com/docs/build-skills) |
| Gemini CLI | `.gemini/skills/` or alias `.agents/skills/` (alias wins on name clash) | `~/.gemini/skills/` or `~/.agents/skills/` | `.agents/skills/` / `~/.gemini/skills/` | [P] [docs](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot (cloud agent / CLI) | `.github/skills/`, `.claude/skills/`, `.agents/skills/` | `~/.copilot/skills/`, `~/.agents/skills/` | `.agents/skills/` / `~/.copilot/skills/` | [P] [GitHub docs](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| VS Code (Copilot harness) | `.github/skills/` (Local sessions also read `.claude/skills/`, `.agents/skills/`) | `~/.copilot/skills/` (Local also `~/.claude/skills/`, `~/.agents/skills/`) | n/a | [P] [VS Code reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) |
| OpenCode | `.opencode/skills/`, `.claude/skills/`, `.agents/skills/` (cwd up to filesystem root) | `~/.config/opencode/skills/`, `~/.claude/skills/`, `~/.agents/skills/` | `.agents/skills/` / `~/.config/opencode/skills/` | [P] [docs](https://opencode.ai/docs/skills/) |
| Amp | `.agents/skills/`, `.claude/skills/` (project and parents) | `~/.config/agents/skills/`, `~/.agents/skills/`, `~/.config/amp/skills/`, `~/.claude/skills/` | `.agents/skills/` / `~/.config/agents/skills/` | [P] [docs](https://ampcode.com/docs/customize/skills) |
| Goose | `.agents/skills/` (recommended); compat `.goose/skills/`, `.claude/skills/` | `~/.agents/skills/`; compat `~/.claude/skills/` | `.goose/skills/` / `~/.config/goose/skills/` | [P] [docs](https://goose-docs.ai/docs/guides/context-engineering/using-skills) |
| Cursor | see note | see note | `.agents/skills/` / `~/.cursor/skills/` | see note |
| Windsurf / Devin Desktop | `.devin/skills/`, `.agents/skills/`, legacy `.windsurf/skills/` | `~/.config/devin/skills/`, `~/.agents/skills/` | `.windsurf/skills/` / `~/.codeium/windsurf/skills/` | [P] [docs](https://docs.devin.ai/desktop/cascade/skills) (see note) |

**Notes:**
- **Cursor.** `cursor.com/docs/skills` and `cursor.com/docs/context/skills` now return HTTP 308 to `docs.grok.com/build/agents-window/skills` (observed 2026-12-03). That page documents "Grok Build Agents Window". It loads `.agents/skills/` and `.cursor/skills/` (project), `~/.agents/skills/` and `~/.cursor/skills/` (user), plus `.claude/skills/` and `.codex/skills/` for compatibility ([P] [page](https://docs.grok.com/build/agents-window/skills)). A search summary of the older Cursor page listed `.cursor/skills/` plus `.claude/skills/` and `.codex/skills/` ([snippet]). I have not researched why the URL redirects.
- **Windsurf.** `docs.windsurf.com/windsurf/cascade/skills` redirects (307) to Devin Desktop docs, which treat `.windsurf/skills/` as legacy.
- **Disagreements.** For Goose and Windsurf, the `npx skills` table targets dirs (`~/.config/goose/skills/`, `~/.codeium/windsurf/skills/`) that the first-party docs no longer list as primary. The safest portable choice is `.agents/skills/` / `~/.agents/skills/` plus `.claude/skills/` / `~/.claude/skills/`.

## 3. `npx skills add`

- **Package.** `skills` on npm, from [vercel-labs/skills](https://github.com/vercel-labs/skills) (MIT). Requires Node ≥ 22.20 ([P] README).
- **Source formats** ([P] [commands.md](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)):
  - `owner/repo`
  - `owner/repo@v1.2.3`
  - full GitHub URL
  - `https://github.com/<o>/<r>/tree/<branch>/skills/<name>` (direct path to one skill)
  - GitLab, Azure Repos, any git URL
  - local path
  - direct `SKILL.md`/archive URL
- **Flags:**

| Flag | Meaning |
|---|---|
| `-g, --global` | install to user dir instead of project (default is project) |
| `-a, --agent <agents...>` | target agents, e.g. `claude-code`, `codex`, `gemini-cli`, `cursor`, `github-copilot`, `opencode`; `'*'` = all |
| `-s, --skill <skills...>` | pick skills by name/glob; `'*'` = all |
| `-l, --list` | list skills in the source without installing |
| `--copy` | copy instead of symlink (symlink is the recommended default) |
| `-y, --yes` | skip prompts |
| `--all` | all skills to all agents, no prompts |
| `--rename <name>` | install one skill under another name |
| `-q`, `--bypass-audit` | quiet; skip skills.sh security audit |

- **Other commands.** `skills use <src>@<skill>` (run without installing), `list`, `find`, `check`, `update`, `remove`, `init`. Project installs write `skills-lock.json`, which is meant to be committed ([P] README).
- **Discovery** ([P] [creating-skills.md](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md)):
  - The CLI checks the repo root `SKILL.md`, then `skills/` (and `skills/.curated|.experimental|.system`), then ~60 agent dirs (`.agents/skills/`, `.claude/skills/`, ...), then paths in a root `skills.sh.json`.
  - It searches up to 3 levels deep. A shallower `SKILL.md` shadows nested ones. If nothing is found, it falls back to a recursive search.
  - It also reads `.claude-plugin/marketplace.json` / `plugin.json` manifests.
  - `metadata.internal: true` hides a skill from discovery.
  - Recommended layout: `skills/<name>/SKILL.md`.
- **Privacy.** Telemetry is on by default. Opt out with `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` ([P] README).

## 4. AGENTS.md

- **What it is.** "A README for agents": plain Markdown with no required fields, placed at the repo root. It is now stewarded by the Agentic AI Foundation (Linux Foundation) ([P] [agents.md](https://agents.md/)).
- **Suggested sections.** Project overview, build/test commands, code style, testing instructions, security considerations, commit/PR guidelines ([P] agents.md).
- **Nesting.** Subprojects may have their own AGENTS.md. "The closest AGENTS.md to the edited file wins". Explicit user prompts override it ([P] agents.md).
- **Readers listed on agents.md.** Codex, Jules, Factory, Aider (`read: AGENTS.md` in `.aider.conf.yml`), goose, opencode, Zed, Warp, VS Code, Devin, UiPath, Junie, Amp, Cursor, RooCode, Gemini CLI (needs `"context": {"fileName": "AGENTS.md"}` in `.gemini/settings.json`), Kilo Code, Phoenix, Semgrep, GitHub Copilot coding agent, Ona, Windsurf, Augment ([P] agents.md).
- **Codex.** Reads global `~/.codex/AGENTS.override.md` or `AGENTS.md`, then one file per directory from the repo root down to the cwd (`AGENTS.override.md` > `AGENTS.md` > fallbacks). It concatenates them root-first, so nearer files take precedence. The 32 KiB total cap is set by `project_doc_max_bytes` ([P] [Codex docs](https://learn.chatgpt.com/docs/agent-configuration/agents-md)).
- **Claude Code** ([P] [memory docs](https://code.claude.com/docs/en/memory)):
  - Since v2.1.277 it reads `AGENTS.md` directly **only if** no `CLAUDE.md`/`.claude/CLAUDE.md`/`CLAUDE.local.md` exists in the cwd or above. This is setting `claude-md-or-agents-md`; `claude-md-and-agents-md` loads both.
  - With a `CLAUDE.md` present, the documented approach is a `CLAUDE.md` containing `@AGENTS.md`, with Claude-specific notes below it. The import never double-loads.
  - Imports resolve relative to the importing file, with a maximum depth of 4 hops. `@` inside backticks or code blocks is not imported.
  - The docs advise against a `CLAUDE.md → AGENTS.md` symlink when anyone uses Windows.
  - Target under 200 lines per file.

## 5. Claude.ai data export

**Official (help center)** ([P] [Export your Claude data](https://support.claude.com/en/articles/9450526-export-your-claude-data)):
- **How to request.** Settings → Privacy → **Export data**, on web or Claude Desktop. It is not available in the iOS/Android apps. A link is emailed and **expires in 24 h**; it may work only once.
- **Who can export.** Free, Pro, Max, and Ultra. Team and Enterprise members can export only if an owner enables "Allow members to export their own data". Primary Owners export the whole org.
- **Included.** Conversation data, account user data, shared voice recordings, a **list of artifacts with links**, and **saved monthly recaps**.
- **Excluded.** Original uploaded files, artifact text, comments, and versions, the Personal Finance dashboard, and legacy artifacts.
- **Split exports.** "Large exports may split across several ZIP files". Unzip each one into its own folder.
- **Schema.** The help center does **not** document file names or the JSON schema.

**Schema (not officially documented; secondary sources only):**
- **Zip-export fields** ([S] simonw/claude-to-sqlite [test fixture](https://github.com/simonw/claude-to-sqlite/blob/main/tests/artifacts.json), Oct 2024):
  - `conversations.json` is an array of conversations: `uuid`, `name`, `created_at`, `updated_at`, `account{uuid}`, `chat_messages[]`.
  - Each message has `uuid`, `text`, `sender` (`human`|`assistant`), `created_at`, `updated_at`, `attachments[]`, `files[]{file_name}`.
  - In the fixture, `chat_messages` are **not** in chronological order, so sort them by `created_at`.
  - The README notes the download "may be missing the `.zip` extension" ([S] [README](https://github.com/simonw/claude-to-sqlite)).
- **Other files.** `projects.json` and `users.json` sit alongside `conversations.json` ([S] [tyashin/Claude-export-data-parser](https://github.com/tyashin/Claude-export-data-parser)). Whether a `memories.json` exists is unverified.
- **Fields seen in the claude.ai *internal API*, not confirmed in the zip** ([S] [jvt.me, 2026](https://www.jvt.me/posts/2026/09/04/claude-chat-export/), [S] [claude-chat-exporter](https://github.com/agarwalvishal/claude-chat-exporter)):
  - Conversation: `model`, `summary`, `is_starred`, `is_temporary`, `platform`, `current_leaf_message_uuid`.
  - Message: `index`, `truncated`, `parent_message_uuid` (root parent `00000000-0000-4000-8000-000000000000`).
  - Content: `content[]` blocks `{type: text|thinking|tool_use|tool_result, text, start_timestamp, stop_timestamp, citations}`.
  - Treat all of these as *may appear*.
- **Timestamps.** ISO-8601 UTC with microseconds and `Z`, e.g. `2026-07-25T09:38:55.311455Z` ([S] jvt.me, simonw fixture).

## 6. ChatGPT data export

**Official** ([P] [Exporting your ChatGPT history and data](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data)):
- **How to request.** Settings → Data controls → **Export data** (web, iOS, Android), or the Privacy Portal ("Make a Privacy Request", which also works when you can't sign in).
- **Availability.** Free, Go, Plus, Pro, and eligible Edu. Not available for Business, Enterprise, or Healthcare.
- **Timing.** It can take up to 7 days. The settings-export link expires 24 h after receipt.
- **Zip contents.** An `index.html` **export viewer** that runs locally. "Conversations are in JSON format; other data may be CSV or other formats." **Older exports contain `chat.html`** instead of the viewer. The schema is not documented.

**Layout changes (secondary):**
- **Sharded conversations.** Conversations are split into `conversations-000.json`, `conversations-001.json`, …, found via `export_manifest.json`. Attachments are extension-less `file_*.dat` files mapped by `conversation_asset_file_names.json`. Privacy Portal exports nest the shards inside a **second zip** ([S] [Gusarovv/chatgpt-export-viewer](https://github.com/Gusarovv/chatgpt-export-viewer), [S] [difegam docs](https://difegam.github.io/chatgpt-to-markdown/explanation/export-format)).
- **No tool/system messages.** "Official exports from mid-2026 no longer contain `tool` and `system` messages" ([S] Gusarovv).
- **Older files.** Exports have historically also contained `user.json`, `message_feedback.json`, and `shared_conversations.json`; this is unverified for current exports.

**Conversation schema** ([S] [difegam data models](https://difegam.github.io/chatgpt-to-markdown/reference/data-models/)):
- **Conversation.** `id`, `conversation_id`, `title`, `create_time` (float, Unix seconds), `update_time` (float|null), `current_node`, `default_model_slug`, `mapping{node_id: Node}`.
- **Node.** `id`, `parent` (null at root), `children[]`, `message` (null at root).
- **Message.** `id`, `author{role: system|user|assistant|tool}`, `content{content_type, parts[]...}`, `channel` (null|commentary|final), `recipient`, `create_time` (float|null), `status`, `weight`, `metadata`.
- **`content_type` values.** `text`, `multimodal_text`, `code`, `execution_output`, `computer_output`, `thoughts`, `reasoning_recap`, `sonic_webpage`, `tether_quote`, `tether_browsing_display`, `user_editable_context`, `system_error`; unknown values are possible.

**Canonical thread:** Start at `current_node`, follow `parent` to the root, then reverse. Branches from edits or regenerations are siblings in `children` and are excluded unless they lie on that path ([S] difegam; same approach in community scripts on the [OpenAI forum](https://community.openai.com/t/decoding-exported-data-by-parsing-conversations-json-and-or-chat-html/403144)).

**What to count:**
- Keep `user` messages, and `assistant` messages with `text`/`multimodal_text` content (string `parts`).
- Skip the following:
  - `system` and `tool` roles
  - `user_editable_context` (custom instructions)
  - `thoughts`/`reasoning_recap`
  - empty parts
  - nodes with null `message`
  - assistant messages whose `recipient` is not `all` (tool calls)

## 7. Google Gemini export

**(a) Consumer Gemini Apps via Google Takeout** ([P] [Download your Gemini Apps data](https://support.google.com/gemini/answer/16920332?hl=en)):
- **Steps.** Go to takeout.google.com and choose **Deselect all**.
  - **"Gemini"** contains **Gems only**.
  - For chats, uploads, and generated media, select **My Activity** → (all activity data) → Deselect all → **Gemini Apps**.
- **Archive.** `.zip` or `.tgz`. Large data is split into multiple archives. The emailed link stays active 7 days. Recurring exports are possible.
- **Record format.** The help page does not describe the record format.
  - Secondary sources give the path `Takeout/My Activity/Gemini Apps/MyActivity.json` ([S] [gemini-chat-exporter](https://github.com/davidmalko87/gemini-chat-exporter)) and say the schema "varies by account and is under-documented".
  - They also describe the data as "often one record per prompt and frequently no model response" ([S] same).
  - HTML (default) vs JSON format choice is [snippet] only.
- **Implication.** This is an activity log, not a conversation tree, so conversation-level stats (longest chat, chat count) may need heuristics such as grouping by time gaps.

**(b) Gemini in Google Workspace:**
- **User export.** Users can export Gemini side-panel history with Takeout by selecting the **"Gemini in Workspace"** product. Side-panel data is "included in 'Gemini in Workspace' data, not under 'Chat'". An admin may need to enable it ([P] [Google Chat Help](https://support.google.com/chat/answer/15345722?hl=en)).
- **Admin export.** Admins can export org data with the Data Export tool. It covers "a complete record of prompts and the responses generated by Gemini" plus attachments ([P] [Export Workspace with Gemini data](https://knowledge.workspace.google.com/admin/migrate/export-google-workspace-with-gemini-data?hl=en)).
- **Vault.** Vault can search Gemini app messages; the fields are Topic (conversation title), Owner, Date and time, prompt and response ([P] [Vault: search Gemini app](https://knowledge.workspace.google.com/vault/search/use-vault-to-search-gemini-app?hl=en)). Since Oct 2026, Vault exports Gemini in Workspace conversations as JSON ([snippet] [Workspace Updates](https://workspaceupdates.googleblog.com/2026/10/google-vault-now-supports-filtered-exports-for-Gemini-in-Workspace.html)).
- **The `Conversation History/conversation_<unixtimestamp>.txt` layout in our sample: no official documentation found.** None of the pages above give folder names, file names, or text format. The parser must be built from the sample's structure (Phase 2). Inspect line patterns and counts only, never print content. The Unix timestamp in the filename is a likely, unverified source for the conversation start time.

## 7c. Observed local sample structure (keys/types only, no content)

Inspected with a script that prints only keys, types and masked timestamp shapes. No message text was read or printed.

- **Gemini in Workspace, `Conversation History/conversation_<unix_ts>.txt`.** Despite the `.txt` extension, each file is a single **JSON object**:
  ```
  title: str
  creation_time: str            # ISO-8601 with offset + microseconds, e.g. 2026-01-01T12:00:00.000000+07:00
  last_modification_time: str
  conversation_turns[]:
    user_turn:   { prompt: str, turn_index: int, turn_last_modified: str }
    system_turn: { text[]: { data: str }, citations[]: { display_text, url }, turn_index: int, turn_last_modified: str }
  ```
  Each turn object holds one `user_turn` *or* one `system_turn`. Per-turn timestamps exist, so rhythm stats (hour, weekday, streak) are possible. Parser: detect by `conversation_turns` key, not by extension.
- **Claude "memory" export (folder of Markdown).** `profile.md` plus `areas/*.md`, each with YAML frontmatter `name`, `description`, `aliases`. It is a **memory summary, not chat history**: no messages, no timestamps. It can't feed counts/rhythm slides; at most a hint for the "top projects" slide (AI layer only). It is not the `conversations.json` export from §5.
- **Claude export manifest (new, Dec 2026).** A small JSON file `{version: "1.0", created_at, total_files, instructions, data_files[]}`. Each `data_files[]` entry is `{category, filename, part, batch_index, export_url}`. Categories seen: `light_metadata`, `projects`, `memories`, `feedback`, `frames`, `claude_code_cloud`, `conversations`. Files are named `<category>-NNN.zip`, and `part` suggests large categories split into several zips. The `export_url` links point to claude.ai, need the user's session, and expire 24 h after creation. Parser rule: the CLI must accept a folder holding the downloaded `<category>-NNN.zip` files (it needs `conversations-*` and optionally `projects-*`). If it is given only the manifest, it should tell the user which files to download. The schema inside `conversations-000.zip` is still to be verified.
- **Not present in the sample:** the downloaded Claude `conversations-*.zip` and any ChatGPT export. Phase 5 needs at least one of them to test the statistics slides on real data.
- **Environment note (Windows):** `python`/`python3` may be Microsoft Store stubs; `py -3` works. README and `dev.sh` should mention `py` on Windows.

## 8. Existing open-source tools (reference only)

- gpt-wrapped (sdan): ChatGPT export → Wrapped page. https://github.com/sdan/gpt-wrapped (site https://wrapped.sdan.io/)
- LangChain "Your Year with AI": Wrapped for ChatGPT and Claude exports; whether the code is open is unverified. https://wrapped.langchain.com/
- claude-to-sqlite (simonw): Claude export → SQLite. https://github.com/simonw/claude-to-sqlite
- chatgpt-export-viewer: offline viewer that handles 2026 shards, `.dat` files, and nested zips. https://github.com/Gusarovv/chatgpt-export-viewer
- chatgpt-to-markdown (difegam): documented ChatGPT export data model. https://difegam.github.io/chatgpt-to-markdown/
- gemini-chat-exporter: Gemini Takeout and userscript → JSON/Markdown. https://github.com/davidmalko87/gemini-chat-exporter
- Built-in recaps: ChatGPT's "Your Year with ChatGPT" (Dec 2025, [snippet] [TechCrunch](https://techcrunch.com/2025/12/22/chatgpt-launches-a-year-end-review-like-spotify-wrapped/)). The Claude export includes "saved monthly recaps" ([P] §5).

---

## Open questions / unverified

1. **Claude zip schema.** No official schema exists. It is unverified whether the 2026 zip includes `content[]`, `parent_message_uuid`, `current_leaf_message_uuid`, or `memories.json`. It is also unverified how artifacts and monthly recaps are stored in the zip. → Check the sample in Phase 2 (keys and counts only).
2. **ChatGPT current layout.** No official source covers shards versus a single `conversations.json`, `export_manifest.json`, nested zips, or whether tool and system messages are still present. Whether `metadata.is_visually_hidden_from_conversation` exists in current exports is unverified; I found no source for it. → Handle all variants defensively.
3. **Gemini consumer Takeout record fields.** Field names (`title`, `time`, `safeHtmlItem`?) and the default HTML vs JSON format are unverified. → Need a synthetic sample, or document it as "JSON only".
4. **Gemini Workspace `conversation_<ts>.txt` format.** Officially undocumented; structure inferred from the sample in §7c (JSON with `conversation_turns`). Only 3 small files seen, so fields may vary.
5. **Cursor.** Cursor's skills docs URL redirects to Grok Build docs. The current Cursor-specific path guidance is unverified beyond that page. The `npx skills` table says `.agents/skills/` and `~/.cursor/skills/`.
6. **Claude Code and `.agents/skills/`.** The docs do not mention it, which suggests it is unsupported (inferred from absence).
7. **[snippet]-only claims** above (Vault JSON export, Cursor's old docs, Gemini HTML/JSON choice, ironclaw's 500 MB note) were not read in full.
