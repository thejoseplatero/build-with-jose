---
description: Reset the triage demo folder to a clean state before teaching
---

Reset this demo folder so the workshop build can happen live, from scratch, in front of the room.

Do these steps in order:

1. Delete the `.claude/agents/` directory and everything inside it, if it exists. This is the whole point of the reset. The room needs to watch the agents get created, not find them already sitting there.
2. Do NOT touch `backup-agents/`. Those are the safety net for a live build that goes sideways.
3. Do NOT touch `.claude/commands/`. That is this command.
4. List what is left in the folder so the state is visible on screen.
5. Tell me in one line whether the folder is demo ready.

If `.claude/agents/` did not exist in the first place, say so plainly. That means the folder was already clean and nothing needed doing.
