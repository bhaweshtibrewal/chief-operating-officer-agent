<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Chief Operating Officer Agent: Find out why you keep being late and if the last fix worked. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Chief Operating Officer: stop being late for the same reason twice

AI COO agent: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Find out why you keep being late and if the last fix worked.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/chief-operating-officer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of slips.py on invented lists: 11 of 20 promises kept, what costs the most days, if a fix helped and the one to try now." width="100%"></picture></p>

</div>

**Chief Operating Officer Agent** is a free, open-source AI agent skill. It counts which promises were kept, names the cause that costs the most days, gives one fix to try and checks later if it worked. It also runs incident reviews and approves scheduled jobs. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>It finds your promises for you</h3>

<img align="right" src="assets/row-1.svg" alt="It finds your promises for you: a captured run" width="470">

Point it at an export of your sent mail or a WhatsApp chat. It works out which Friday you meant. You do not have to keep a list.

<br clear="all">

<h3>One cause, one fix, then a check</h3>

<img align="right" src="assets/row-2.svg" alt="One cause, one fix, then a check: a captured run" width="470">

It names one thing to change. Weeks later it compares before and since and says keep it, wait or take it out.

<br clear="all">

<h3>The message to whoever waited</h3>

<img align="right" src="assets/row-3.svg" alt="The message to whoever waited: quoted from the worked example" width="470">

It gives the reason, what changed and a date you can keep.

<br clear="all">

**What it won't do:** running the day or dispatching agents (use the [Chief of Staff Agent](https://github.com/bhaweshtibrewal/chief-of-staff-agent)) or daily checks, accounts and renewals (use the [Operations Manager Agent](https://github.com/bhaweshtibrewal/operations-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### It finds your promises, you do not have to keep a list

Nobody writes down "I'll send it by Friday". Point it at an export of your sent mail or a WhatsApp chat:

```text
$ python3 -I find_promises.py sent.mbox --me <your address>
7 messages read, 6 from you, 2026-04-13 to 2026-04-28
6 lines with a day: 4 read like your promise, 2 to check. Written to promises-draft.csv, nothing else changed
```

It works out which Friday you meant from the day you wrote. It reads seven languages and marks what may be a meeting or
somebody else's job. It runs on your machine and shows counts only. It cannot hear a promise made in a call.

### One cause, one fix, then a check

A chat gives you five process tips. Here a small script counts your own late promises by cause and names the one that
costs the most days. Weeks later it compares before and since and tells you to keep the fix, wait or take it out. The
picture at the top is a real run on the invented lists in `examples/`.

### Fifteen minutes on a Friday

The guide shows where promises hide in mail, calendar and code, gives twelve causes with a first fix for each and
drafts the message to whoever waited.

1. **The Friday review.** Kept and late promises, the cause that costs the most days and one change.
2. **The check of a fix.** Before and since, with "too early" when there are too few promises.
3. **Incident reviews.** Times, impact, the system reason and one change with an owner. Never a name.
4. **Scheduled jobs.** Eight checks before a job runs alone at night.
5. **Pilots.** A week on one project before a paid tool spreads.
6. **With several teams.** The full weekly review, conflicts over a file or a week and OKRs.

Both worked examples are in `references/`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/chief-operating-officer-agent
cd chief-operating-officer-agent/examples
python3 -I ../skills/chief-operating-officer-agent/scripts/slips.py promises.csv --fixes fixes.csv --today 2026-05-08
python3 -I ../skills/chief-operating-officer-agent/scripts/find_promises.py sent.mbox --me Ana
python3 -I ../skills/chief-operating-officer-agent/scripts/slips.py promises.csv --fixes fixes.csv --today 2026-05-08 | grep "ONE FIX"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/chief-operating-officer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add chief-operating-officer -- npx -y bhaweshtibrewal-crew --only chief-operating-officer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/chief-operating-officer-agent.md` (this role's answers). If they are missing it uses its
defaults, does the task and then offers to save your answers, showing every line first. Say "reconfigure" later to
change them. It never stores a secret (only the
name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/chief-operating-officer-agent/SKILL.md` plus 9 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus `scripts/find_promises.py` and `scripts/slips.py`, Python with the standard library only. It uses no network, no background
   process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- One change at a time. A change with no failure behind it waits.
- Counts, never percentages, below ten items. A better count is not proof and you say so.
- Blameless. When something fails, name the gap, never a person or an agent.
- `due` is the first date the other side heard. A moved date does not erase a slip.
- A rule that did not help comes out. One rule lives in one file.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We keep being late. Why?"
- "Run the weekly ops review." (fifteen minutes, one founder or a team)
- "Did the new rule help?"
- "This hand-off failed twice. Fix the process."
- "Write the post-incident review for yesterday's outage."
- "Approve this new scheduled job."
- "Marketing and engineering both want the release week. Decide." or "Check our OKRs for the month."

## Example prompts

```text
Here is what I promised in the last six weeks and when it was done. Why am I always late?
Here is this week's work log. Run the ops review and propose up to three process changes.
Two teams both claim the release week. Here are their asks. Decide and write it up.
Write a blameless post-incident review for this outage timeline.
Draft next quarter's OKRs for the support team with targets and data sources.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Chief Operating Officer Agent is one folder in the open Agent Skills format (`skills/chief-operating-officer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install chief-operating-officer-agent@bhaweshtibrewal` or copy `skills/chief-operating-officer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/chief-operating-officer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/chief-operating-officer-agent
mkdir -p ~/.agents/skills && cp -R chief-operating-officer-agent/skills/chief-operating-officer-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Chief Operating Officer Agent?

Chief Operating Officer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It counts which promises were kept, names the cause that costs the most days, gives one fix to try and checks later if it worked. It also runs incident reviews.

### Is Chief Operating Officer Agent a Claude skill?

Yes. Chief Operating Officer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Chief Operating Officer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Chief Operating Officer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/chief-operating-officer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Chief Operating Officer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Chief Operating Officer Agent installed?

Run `npx skills add bhaweshtibrewal/chief-operating-officer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Chief Operating Officer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install chief-operating-officer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/chief-operating-officer-agent
/plugin install chief-operating-officer-agent@chief-operating-officer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/chief-operating-officer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/chief-operating-officer-agent
cp -R chief-operating-officer-agent/skills/chief-operating-officer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/chief-operating-officer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/chief-operating-officer-agent/SKILL.md          the workflow (Agent Skills format)
skills/chief-operating-officer-agent/scripts/slips.py   why promises slip and if the last fix worked
tests/                            standard-library tests (python3 -I tests/run_all.py)
examples/                         invented input files for the runs on this page
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/chief-operating-officer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/chief-operating-officer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Chief%20Operating%20Officer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/chief-operating-officer-agent/edit/main/skills/chief-operating-officer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Chief Operating Officer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
