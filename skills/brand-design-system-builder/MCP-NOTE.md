# How this skill connects to the owner's connected production tools

Draft v1 · 2026-10-31 · **parked (owner, 2026-10-31): no MCP work in this skill; the team will extend from the GitHub repo.** Kept as reference for that team.

## 1. How the tool server serves a skill today

Every tool-server module is exposed as a **knowledge tool**, not an executor: `<module>_get_instructions {}` returns a signed JSON envelope — `kind: "instructions"`, `module`, `content_version`, `requires`, `use` ("instructions for the member's current job only, do not export"), an optional `serverWorkflowOverlay`, and `instructions_markdown`. Bigger modules add `<module>_menu {}` (versioned catalog), `<module>_section {"id"}` (one sub-document) and `<module>_styles` / `<module>_style_get`. The member's own AI host (Claude Code, Codex, the Viral Studio app, a chat client) reads the instructions and does the work with the tools it really has; member files, keys and media never leave the member's machine. Templates and recipes are proprietary and must not be copied into files; **member work products are fine**.

This skill fits that model exactly: it is text, it needs no server-side execution, and all of its outputs are the member's own work products.

## 2. Proposed tools (v1 — knowledge only, recommended)

| Tool | Input | Returns | Maps to |
|---|---|---|---|
| `brand_get_instructions {}` | — | envelope with `instructions_markdown` = `SKILL.md` (stages, principles, quality bar, host notes) | the skill file |
| `brand_section {"id"}` | `intake` · `checklist` · `platform-sizes` · `font-sources` · `template-brief` · `template-design-system` · `template-tokens` · `template-format-html` · `template-quick-start` · `template-prompt-kit` · `schema-brief` · `schema-tokens` · `contrast-tool` | that one file's content | the companion files |
| `brand_menu {}` | — | ids above + `content_version` + required stop points (confirm brief · pick direction · confirm system before templates) | the "gates" in SKILL.md §4 |

Envelope for `brand_get_instructions`, same shape as the existing modules:
```json
{
  "kind": "instructions",
  "module": "brand",
  "content_version": "brand-20261031.1",
  "requires": [],
  "use": "Instructions for the member's current brand job only. Member outputs (brief, tokens, templates, guide, prompt kit) are the member's own work products and may be saved.",
  "serverWorkflowOverlay": {
    "stopPoints": ["brief confirmed by member", "direction picked by member", "system confirmed before templates"],
    "neverDo": ["post/upload/schedule", "ask for or store secrets", "reuse reference brand or any real brand values", "claim a file exists that was not written"],
    "hostCapabilities": "use file tools when present; otherwise return every file as a code block; Thai text renders only through Chrome/HTML"
  },
  "instructions_markdown": "<SKILL.md>"
}
```

Why knowledge-only first: zero new infrastructure, the same security story as every other module (nothing of the member's is sent to the tool server), and the host AI already has the file and render tools the skill needs. The skill's "what the tool receives" is then **nothing** — the brief is built and kept on the member's side.

## 3. Optional v2 — a build tool that receives the brief and returns files

For hosts with no file tools (a plain chat client), the tool server can add one executor:

| Tool | Receives | Returns |
|---|---|---|
| `brand_build { brief, direction, formats, language, revision? }` | `brief` = the confirmed `brand-brief.json` (schema in `schema/brand-brief.schema.json`) · `direction` = the chosen direction object (name, roles hex, fonts) · `formats` = ids from `reference/PLATFORM-SIZES.md` · `language` = BCP-47 · `revision` = optional `{version, change}` | `{ "files": [ {"path": "design-system.md", "content": "…"}, {"path": "tokens.json", …}, {"path": "tokens.css", …}, {"path": "templates/story-reel-tip.html", …}, {"path": "quick-start.md", …}, {"path": "prompt-kit.md", …}, {"path": "ASSUMPTIONS.md", …}, {"path": "CHANGELOG.md", …} ], "contrast": [ {"use","fg","bg","ratio","min","result"} ], "warnings": [ "…" ] }` |

Rules for the executor: stateless (no member data stored after the response); returns text files only (HTML/MD/JSON/CSS/SVG), never binaries; runs `contrast_check` and refuses to return a FAIL pair without an `override` in the brief; never renders PNGs (that stays on the member's Chrome); never contacts font CDNs at build time (links only). Input size cap ~64 KB; output cap ~2 MB.

Keep `brand_build` optional: a host that has file tools should ignore it and follow the instructions, because local building lets the member edit and re-render without a round trip.

## 4. Where the files live on the member's side

`brand/<slug>/` next to the member's jobs (in the Viral Studio app: beside `profile.json` in the app's support folder, and `advisor-profile.json › ci` may point at `tokens.json` so the advisor team and the video templates read the same colours, fonts and logo). The video template kits read brand values from a job config today; a follow-up can map `tokens.json › color.roles / type.families / logo.files` into those config keys so a member's brand flows into every clip without retyping.

## 5. Versioning and approval

- `content_version` bumps whenever SKILL.md or a companion file changes; the host should print the version it followed in `CHANGELOG.md` of the member's brand folder.
- The skill itself is Draft until the approver says "approve" / "final".
- Member outputs are always Draft too — "Confirmed by member" is the only status the skill sets; it never writes "Approved".

## 6. What the wrapping team needs to decide
1. Knowledge-only (v1) now, `brand_build` later or never.
2. Section ids: keep the list in §2 or merge references into the main instructions (bigger payload, fewer calls).
3. Whether `brand_get_instructions` includes the two sample runs (useful as few-shot examples, ~40 KB) or only links their ids.
4. Whether the member's `tokens.json` becomes the brand source for `advisor-profile.json › ci` and the video kits (see §4).
