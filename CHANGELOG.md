# Changelog

All notable changes to Chief operating officer are listed here. Versions follow semantic versioning.

## v0.6.3

- `find_promises.py` reads every line of a chat message. Before, only the first line of a longer message was read.
- It finds a promise in a line that also names an earlier day, such as "As agreed on 14 April, I'll send it by Friday". Such a line was left out without a word.
- With two days in one line it takes the one that stands first, as it says. "Friday 24 April" and "end of day Friday" are one day.
- It reads only your own mail: `--me ana` no longer takes the mail of Joana.
- It reads an answer written under the quoted mail, keeps the items of a list apart and understands web mail with coded signs and curly apostrophes. It marks 24/7 for a check.
- It reads chat times such as 10:00 a. m. and names a file in which it found no message.
- `slips.py` no longer says "none this week" when one big accident stands above a cause that keeps coming back. With two fixes for one cause the newest one decides, in any order of the file.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Chief Operating Officer: stop being late for the same reason twice". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.0

- New: `find_promises.py` drafts the list of promises from an export of your own sent mail (.mbox or .eml) or a WhatsApp chat. It works out the day from the day you wrote, in seven languages, leaves out quoted answers and signatures and marks lines that may be a meeting or somebody else's job. It runs on your machine, shows counts only and never writes over a file.
- Changed: the agent no longer asks for a list nobody has. It asks for sent mail or a chat.

## v0.5.0

- New: `slips.py` counts kept and late promises, names the cause that costs the most days, gives one fix and compares the time before a fix with the time since. It says when there are too few promises to judge and when a fix should come out.
- New: `references/friday-fifteen.md`, with where promises hide, twelve causes with a first fix each and the message to whoever waited.
- The path for one founder comes first. The routines for several teams moved word for word into `references/running-with-teams.md`. `SKILL.md` is shorter and gives a result before it asks questions.
- The worked example is six weeks of one small company. The team example is kept as `worked-example-team.md`.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `chief-operating-officer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
