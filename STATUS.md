# Penn Carey Law AI Resources — Status

**Updated:** 2026-12-03

December freshness pass (`fix/december-freshness`, 2026-12-03): Claude lineup now Fable 5.2 (Nov 9) / Opus 5.5 / Sonnet 5.5 / Haiku 5.5 (Oct 7), Max 20x renamed Ultra, new Fable quote, effort levels incl. Extra high, Sonnet 5.5 safeguard fallback. Gemini CLI card replaced by Google Antigravity CLI (Gemini CLI lost its free/individual tier June 18, 2026). ChatGPT Agent Mode → ChatGPT Work; OpenAI API → GPT-6 family. Westlaw → CoCounsel & Deep Research (Westlaw Advantage); Lexis+ AI → Lexis+ with Protégé. Harvey open to adjuncts (email ITS first) and ML/SJD, 120-day retention. Copilot Premium approved Low/Mod/most High. PennChat FAQ's no-internet quote removed (web search is on Penn's roadmap); network wording now "on-campus network or GlobalProtect". Cowork projects now sync. Reviewed-tools list rechecked: Littleton Fellows, Workday training, irreversible account migration, Cowork hoped-for by end of 2026, Zoom AI Companion caveat, ISC agentic-AI guidance link, LLM Gateway Low Risk only. Fall office hours ended; spring dates TBD. Signage now PennChat / Claude / ChatGPT EDU + Harvey & Legora. PennChat picker rechecked Dec 3: Premium Opus 4.8/4.7, GPT-5.4; Balanced Sonnet 5.5 (new)/5/4.6, GPT-5.1, GPT-5.4 Mini; Economical Haiku 4.5, GPT-5.4 Nano, GPT-5 Nano. Web search is live but only in the two pinned "with document generation" Sonnet entries (5 and 4.6); plain Sonnet 5.5 has Artifacts only. Polk confirmed (Dec 3): Skills/connectors still off in Penn Claude; Cowork staff pilot still running; Westlaw/Lexis renames stand; spring office-hours dates TBD. Unconfirmed: whether PennChat's Agent Builder offers web search as a tool.

Opus 5.5 lineup screen (`fix/opus-5-5-lineup`, 2026-09-27): Opus 5.5 (released 2026-09-22) replaces Opus 5 across `#which-model-claude`, the Claude card, the Getting Started recommendation, the PennChat note, and the 1L guide. Opus 5.5 is now the hard-reasoning pick and Fable 5.1 is reserved for the heaviest jobs, following Anthropic's "performs at the level of Claude Fable 5.1 on most work." New effort-level paragraph from the help article "Change the model, effort, and thinking settings." Not rechecked: PennChat picker (still dated 2026-09-03; needs Penn network), and whether Penn Enterprise exposes Opus 5.5 or has updated the Premium tier's "Fable 5" wording. Watch for Sonnet 5.5 / Haiku 5.5 ("in the coming weeks").

1L guide published (`feature/1l-guide`): `1L-guide.html`, served at `/1L-guide`, the student-facing companion to Polk's 1L talk (deck at pennai.law/slides/1l-ai-study-partner/). Practical-first: access, course rules, the trainer test, the traffic light, six study routines, four habits, a toolkit section (apps, models, Projects, Skills, Claude Code, PennChat, connectors, further guides), then the learning science. Linked from `index.html` (hero audience note, a `#for-1ls` callout on Getting Started with a jump-bar entry) and from pennai.law (home hero button, Training Materials project page, Toolkit 1L page). Skills and connectors are described as not yet enabled in Penn Claude (Polk, 2026-09-13).

Tool catalog compacted in Getting Started (`feature/compact-tool-cards`): all 12 cards now use a horizontal title + logo lockup and a unified badge row displaying explicit Data Risk badges (matching Penn ISC data classification: High, Mod, Low, or Personal) alongside access and mode tags.

Penn Law ITS announced purchasing details for Penn Enterprise Claude, now incorporated across `index.html` and `agentic-ai-security.html`:
- Standard ($16/mo): 112 msgs/5h rolling, $50/wk API allocation.
- Premium ($50/mo): 225 msgs/5h rolling, $250/wk API allocation, includes Fable 5.
- Both tiers require a fiscal-year commitment; Standard can upgrade to Premium during the year. Faculty purchase via research funds; staff via departmental funds (`itshelp@law.upenn.edu`).
- Claude Cowork is not currently available through Enterprise (under University review; staff pilot continues).
- Access table staff glyphs for Claude.ai and Claude Code updated to ◆.
- Model guidance (`#which-model-claude`) and institutional policy listings updated.

- Claude.ai and ChatGPT aligned on equal footing across access table, cards, and policy/security sections: both offer Enterprise (via ITS with research funds; Low & Mod clearance) or personal subscriptions (Plus/Pro, Pro/Max; Low Risk only) with research funds. Staff licenses for both funded via departmental budgets.

- Structural and flow improvements implemented on `feature/structural-improvements`:
  - **Inverted Getting Started**: Orientation prose (*"What Can AI Actually Do?"*) moved to the top of the pane with `#orientation`, followed by the Access Table, Adjunct Faculty notice, and categorized tool catalog.
  - **Deduplicated Tool Cards**: Canonical technical cards established in *Agentic & Advanced* for Claude Code (`#card-ag-claude-code`) and Claude Cowork (`#card-ag-claude-cowork`), with clean handoff CTAs from compact identity cards in *Getting Started*.
  - **Per-Tab In-Page Jump Lists**: Added `.tab-jump-bar` single-line scrollable pill nav across all five tabs, with intelligent scroll alignment in `activateFromHash` and jump-click interception (`block: 'start'` with `scroll-margin-top: 70px` for headings; `block: 'center'` for cards).

- Claude Code access updated across the portal (`feature/1l-claude-code`): 1Ls are provisioned with Claude Code as part of Penn Enterprise Claude. Access table 1Ls column updated to ✓ (matching Claude.ai), `#card-claude-code` badge updated to `◆ Enterprise via ITS · Fundable`, and card/policy descriptions updated.
- Hero metadata and footer updated (`fix/hero-meta-date-and-audience`): exact date set to September 11, 2026, and audience note clarified for student- or staff-specific guidance linking to Penn Law ITS.
- Site scrub for accuracy, consistency, and freshness (`fix/scrub-accuracy-and-freshness`):
  - Harmonized Claude.ai 1L description to "provisioned for 1Ls" in the Getting Started access table.
  - Linked PCL ITS Zoom AI Companion Guide to its official ITS documentation page (`index.html`).
  - Updated PCL ITS school-specific user guides enumeration to include Claude and Legora (`index.html`).
  - Freshness dates: updated hero meta and footer dates across `agentic-ai-security.html`, `claude-skills.html`, `colophon.html`, and `license.html` to September 2026 / September 11, 2026.
  - Audited and verified all 96 external URLs, internal anchors, brand guidelines, and faculty voice.

**Where it stands:** Accuracy, consistency, and freshness scrub complete. Ready for PR and merge.

**Next:** Remaining review items: visible search field. Update July ITS review stamp when ITS re-reviews.

**Open:** At 375px only two tabs fit and the header wordmark wraps to three lines. Unconfirmed cells: Legora for adjuncts (○ or ✓), Westlaw/Lexis for staff (—). Eddie's lessons.md calibration is still to paste.

