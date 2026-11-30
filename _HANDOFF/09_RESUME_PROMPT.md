# 09 Resume prompt

Paste the text below into a brand-new Claude Code session opened in the project folder (`D:\claude_markeiting`, or wherever you copied it).

---

```
You're continuing the VR2UAL Media marketing project from a previous chat. Everything you need is in the _HANDOFF folder in the project root.

1. Read every file in _HANDOFF in order: 00_READ_FIRST.md, 01_PROJECT_OVERVIEW.md, 02_CHAT_HISTORY_SUMMARY.md, 03_DECISIONS_AND_RULES.md, 04_CURRENT_STATUS.md, 05_FILE_INVENTORY.md (skim), 06_TRACKER_SNAPSHOT.md (skim), 07_TOOLS_AND_CONNECTORS.md, 08_OPEN_ITEMS_AND_NEXT_STEPS.md.
2. Then read CLAUDE.md in the project root. It's binding and wins over anything else. Also read .claude/skills/gallery-reel/SKILL.md.
3. Check that the tools work: ffmpeg on PATH, Python with pillow, openpyxl and playwright, and the Higgsfield connector. Tell me what's missing. Don't read or print .env.
4. Summarize back to me: what the project is, the key rules (approval, no numbers, real rooms only, Kayla voice-over at ~1.27x, no on-screen credit tag, caption credit format, one CTA), the status of every post (P001–P011 and P012-tour001, all "Needs review"), and the open items.
5. Then stop and ask me what to do next. Don't generate anything, spend credits, schedule or publish until I tell you.

We stopped right after P012-tour001 (Mona Club Miami walkthrough) was delivered for review. I hadn't approved it yet.
```

---

The whole project folder (including `assets/` and `outputs/`) must be on the new machine; this package doesn't contain copies of the project files.
