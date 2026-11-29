# Open questions for the skill owner — Brand Design System Builder (Approved v1.2 · 2026-11-01 · opened as Draft v1 2026-10-31)

Answer in one line each; "default" keeps what the skill does now.

1. **Logo artwork.** The skill gives logo *direction* and, if asked, a labelled draft SVG wordmark/monogram built from the chosen font. Should it ever produce a symbol/icon logo, or always stop at direction and hand off to a designer / an image tool? (default: direction + optional draft wordmark only)
2. **AI images.** When the host has an image tool, may the skill generate sample imagery for the system (mood tiles, pattern) on its own, or only when the member asks and confirms any credit cost? (default: only when asked, cost confirmed, labelled)
3. **Fonts.** Open-licence only, or may members name commercial fonts they own (recorded, not redistributed)? (default: both, with licence named; open fallback always given)
4. ~~Second example~~ — settled 2026-10-31: one reference design system is the only named example; no other brand is referenced in the skill.
5. ~~Notion card~~ — answered 2026-10-31: Notion is not part of this project.
6. **Member brand → video kits.** Should `tokens.json` become the brand source that `advisor-profile.json › ci` and the template configs read (MCP-NOTE §4)? That is a separate small job in `tools/` and the advisor schema. (default: not yet)
7. **Format list.** Keep the ≤ 5 formats offered per member (from their platforms), or always build the full set for every platform they named? (default: ≤ 5, member picks)
8. ~~MCP / chat-only hosts~~ — answered 2026-10-31: no MCP work now; the team extends it themselves from a GitHub repo. `MCP-NOTE.md` stays as reference only.
9. **Language of the skill file.** SKILL.md is in English (the spec was English) with Thai triggers; team skills are Thai-first. Keep English for the member-facing MCP module, or add a Thai twin? (default: English + Thai triggers)
10. **Approval and naming.** Who is the approver for this skill, and should the folder name stay `brand-design-system-builder` (no `opc-` prefix, since it is not a clip template)? (default: as is)
11. **Team shape and gates** — see `WORKFLOW.md` §8 (1+4 agents or 1+3 · keep gate M3 · QC fix rounds ≤ 2 · target repo name and whether sample PNGs ship).
12. **Task source.** If this brief came from Alfred, say so and I will send the notify-alfred report; I did not run it because the source was not stated.
