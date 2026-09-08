# From Prompt to Agent

A five session course for non-developers who already know prompts, chaining, and skills. Nothing gets installed but a Claude account, and nobody writes code.

The spine question the whole thing hangs on: **when the situation is ambiguous, who chooses?** If you wrote the rule, it is a workflow. If the model reads the situation and picks, it is an agent.

## What is in here

| Path | What it is |
|---|---|
| `course-spine.html` | The course overview. Start here. Links to every session. |
| `session-01/` | Workflow or agent? The distinction, and the loop underneath it. |
| `session-02/` | Build one. Three specialists and a routing decision you are not allowed to write. |
| `session-03/` | How do you know it works? Evals, built around a live regression. |
| `session-04/` | Give it your knowledge. Retrieval, and what it does at the edges. |
| `session-05/` | Make it run without you. Loop engineering, and the restraint half. |
| `demo/` | The live demo folder for session 02. See its own README. |
| `workshop-90/` | A standalone 90 minute workshop. Sessions 01 to 03, compressed. |
| `index.html` | **Teaching Desk.** Every file, one page. Bookmark this. |
| `bookmarks.html` | Import into Chrome for a folder of all 25 links. |
| `pm-vs-designer.html` | Bonus. Two agents who argue over a design decision. |

Every session folder holds the same three files:

- `deck.html` — the projection deck. Arrow keys or space to move, `G` opens a jump index.
- `instructor-guide.html` — block by block timing, what to say, what to watch for, and a recovery playbook.
- `handout.html` — the student worksheet. Built to print.

Open any of them by double clicking. They are self contained, no server needed.

## Published versions

The same files are published as artifacts, which is what you send people:

- Course spine: https://claude.ai/code/artifact/1f9a08dc-5c3f-4b4d-ae5e-07b61a769acf

Every session card on that page links to its own deck, guide, and handout.

## Running the course

Each session is 90 minutes and runs the same shape: teach twenty, build forty, score twenty, debrief ten. Order matters, every session depends on the one before it.

Each session has one engineered moment. The instructor guides mostly exist to protect it:

1. They audit their own best build and count zero decisions in it.
2. Message five, where the room disagrees before the model answers.
3. The live regression, where a sensible fix breaks a case nobody was watching.
4. The gap test, where a grounded agent invents an answer that reads exactly like the real ones.
5. You saying out loud that you do not have a clean answer about what should never be automated.

## The 90 minute version

`workshop-90/` is the same material cut down to a single standalone session for
rooms you only get once. It uses the same scenario and the same demo folder.
Read its README before running it; the setup risk is different because there is
no earlier session to send homework.

## Before session 02

Reset the demo folder so the build happens live:

```bash
bash agents-course/demo/reset.sh
```

Or type `/reset-demo` in the Claude Code app. Either way, run it every cohort. See `demo/README.md`.

## Before session 03

Do **not** run the reset. Session 03 needs session 02's agents alive in order to break them.
