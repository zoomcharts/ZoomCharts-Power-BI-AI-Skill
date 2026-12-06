# Host presentation and selection

Use the host's available capabilities to deliver the same illustrated configuration choices and wireframes. Do not infer the host from an installation path, invent a messaging API, or require a personal lifecycle skill. The host's current display contract takes precedence.

## Codex and hosts with conversation visualization

Keep the supported in-conversation visualization route, task-owned presentation location and existing display contract. Cards use `window.openai.sendFollowUpMessage({prompt,title})` when that function is available. Preserve its payload, visible sending/success/failure states and explicit conversation follow-up. Do not replace this route with a local preview or clipboard flow merely because Claude support is installed.

## Claude Code desktop

In a local desktop session, generate the options HTML with `scripts/render-feature-cards.py --standalone` or `scripts/render-report-plan.py --stage options --standalone`. The opt-in wrapper declares UTF-8 and a responsive viewport for direct browser opening; default embedded output remains unchanged. Present its task-owned HTML path as a clickable file link for the built-in Browser pane; use supported preview tools if available. The wireframe stage uses `scripts/render-report-plan.py --standalone` and the same HTML preview route, in a later reply after the required configuration decision. This is an in-app preview beside chat, not a claim that arbitrary HTML is embedded between messages. A generated HTML preview does not require a dev server, public hosting or a connector.

```text
python <skill>/scripts/render-feature-cards.py --visual combo --context <task>/context.json --standalone --output <task>/options.html
python <skill>/scripts/render-report-plan.py --plan <task>/plan.json --standalone --output <task>/wireframe.html
```

Check that the Browser preview is available and the actual illustrations render before claiming delivery. If tools cannot inspect that surface, state the limitation and let the user open the linked file; do not count file creation as verified delivery. Do not ask for blind approval after a known preview failure. Repair the route or supply a reviewable image fallback with the limitation disclosed. Preserve configuration and build approval sequencing.

When direct conversation messaging is absent, cards offer **Copy selection** for planning or **Copy interest** for discovery. Clicking exposes the complete message and attempts clipboard copying. The user must paste and send it in chat. If copying is blocked or unavailable, the read-only text remains focusable and selectable for manual copying. A user can also type the option title/ID or custom direction directly in chat. No clipboard permission change is required.

A local highlight, copied text, preview interaction or agent-generated click is not a user selection. Read the actual user reply, confirm the applicable option and question, and carry the selected configuration into the later wireframe/report. Discovery interest alone does not authorize report changes. No documented arbitrary-preview-to-Claude-conversation messaging bridge is assumed by this skill.

For SSH/WSL sessions, scripts and external resources can be restricted by the desktop version or organization policy. Check the actual environment; do not weaken security settings to make cards work. Use a disclosed reviewable fallback if scripts cannot run. Browser/clipboard support does not establish Power BI model access or Windows Desktop automation capability.

## Outcome checks

Before relying on a host route, check the following in the available surface:

- Illustrations, labels and any defining demo interactions render; essential content is available without a network dependency introduced by the selection fallback.
- For Map and Shape Map category-icon cards, verify recognizable category symbols on the map and the same symbols beside their category labels in the legend (three symbols in the bundled fixture). The shipped renderer embeds SVG geometry for these symbols; no Lucide global, icon font or remote script is required. Check at the displayed card size, including after resizing. A map outline, empty icon placeholder or nonempty preview container cannot establish this outcome. Repair missing symbols before presenting the card as verified; if the host cannot display SVG, provide a disclosed reviewable image fallback or keep delivery unverified.
- Without the conversation API, the button exposes the correct product, option ID/title and planning question/stage, or a discovery-interest message. Successful copying reports copied, never sent.
- With clipboard access denied or absent, the full message remains visible, keyboard-selectable and usable by manual copy. Test a second card so its message cannot be confused with the first.
- With the conversation API available, the existing send flow is used without clipboard UI. Check successful follow-up and visible failure/retry behavior; a mocked API checks routing only, not real conversation receipt.
- After the user sends a choice, its exact configuration is reflected in the next planning step. A missing reply leaves the decision pending.

If a route cannot be exercised, keep that outcome unverified. Browser tests of generated HTML do not certify every desktop version or prove end-to-end Claude or Codex integration.

## Prerequisites and sources

Python 3.10+ and the complete skill resources are sufficient to generate the cards. Claude Code desktop needs a working HTML Browser preview with scripts enabled for these interactive illustrations. Model/report authoring still requires Microsoft's separately configured skills and tools; discover capabilities rather than assuming another host's tool names or authenticated sessions.

See [Claude Code desktop preview documentation](https://code.claude.com/docs/en/desktop#preview-your-app) and [Claude Code skill discovery](https://code.claude.com/docs/en/skills). No Claude-specific browser messaging API, background listener or automatic selection polling is installed.
