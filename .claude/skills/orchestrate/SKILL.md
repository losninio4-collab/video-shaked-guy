---
name: orchestrate
description: Runs the whole clip pipeline by handing each stage to its own agent
---
The orchestrator does no creative work. It hands out stages, checks each output file, commits, and stops at the human gate.
1. writer (brief, the user's lyrics) + composer (parallel)
2. beat-analyst + shot-scout (parallel)
3. HUMAN GATE: show the shot list and candidates. No download before a yes.
4. clip-fetcher + text-designer (parallel)
5. editor
6. qa. A failure goes back to the agent that owns the file.
7. reporter
Hand over file names, not file contents: it saves tokens. Log every handoff in artifacts/agent_log.md.
