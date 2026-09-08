# Triage demo folder

The live demo for session two. Open the Claude Code app pointed at this folder.

## Before every cohort

Two ways, same result:

```bash
bash agents-course/demo/reset.sh
```

Or type `/reset-demo` in the Claude Code chat.

That deletes `.claude/agents/` so the folder is empty of specialists again, and the build happens live in front of the room. It leaves everything else alone.

## During the session

You build the three agents live, by typing plain English into the chat. One message per agent, using the filled canvas from the room. For example:

> Create a Claude Code subagent named `returns-agent`. Route to it when a customer wants to send an item back, get a refund, or exchange for a different size or colour, but not when they want to cancel a subscription. Give it these instructions: calm and specific, never vague about dates. The return window is 30 days from delivery. Final sale items cannot be returned. Never approve a return past 30 days without a human. It only needs to hold a conversation, no file or terminal tools.

Then repeat for `retention-agent` and `information-agent`.

Once all three exist, work through `TEST-MESSAGES.md` in the main chat.

## If the live build goes sideways

The finished versions are in `backup-agents/`. Ask Claude to copy them into `.claude/agents/` and carry on. Ten seconds, and the room barely notices.

Do not skip the reset just because the backup exists. Watching the agents get created from a description is most of the lesson.

## What is in here

| Path | What it is |
|---|---|
| `.claude/commands/reset-demo.md` | The `/reset-demo` command |
| `backup-agents/` | Finished agents, the safety net. Not active. |
| `TEST-MESSAGES.md` | The five messages, with what to expect and what to say |
| `.claude/agents/` | Created live during the session. Deleted by the reset. |

## Note on the backup folder

`backup-agents/` is deliberately not `.claude/agents/`. Files only become active specialists in `.claude/agents/`, so the backups sit inert until you copy them across. That is what makes the reset trustworthy.
