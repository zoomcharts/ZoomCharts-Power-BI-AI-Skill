# Prerequisites

Requirements depend on the work. Planning can begin with fewer capabilities than building, querying or previewing a report. A skill supplies workflow instructions and resources; live tools and permissions are configured in the AI host separately.

## Requirements by task

| Task | Required capabilities |
| --- | --- |
| Read guidance or discuss chart choices | An AI host able to read the complete skill and relevant references |
| Check for skill update notifications | Python 3.10+ and permitted HTTPS access to the public GitHub release manifest; optional user-cache writes. If unavailable, guidance remains usable without a freshness check |
| Inspect local data and generate planning illustrations | Local file access; Python 3.10+ for bundled Python helpers; a way to view the generated HTML/images; a suitable reader for the chosen data format |
| Author or validate local PBIR/PBIP | Microsoft's report-authoring skill; Node.js 20+ and npm; the Microsoft report-authoring CLI; access to the project and supported schema sources |
| Query or edit a semantic model / DAX | Microsoft's semantic-model-authoring skill and its configured model tools, connected to the exact Desktop, local-file or Fabric model |
| Preview and inspect a report in Desktop | Windows, Power BI Desktop, the selected Microsoft's preview/bridge workflow and its required tools; permission to operate the intended report |
| Exercise visual interactions through the AI | A host with the required UI/interaction tools and explicit permission for those actions |
| Read or publish Fabric/Power BI service items | An authorized Microsoft connection or Azure CLI workflow, the correct workspace permissions and applicable Microsoft entitlements; explicit authorization to publish |
| Recover unavailable exact Desktop schemas from public installers | Windows, Python 3.10+, Node.js 20+, Windows PowerShell and 7-Zip with CAB/MSI support; several GB of temporary space and access to official download sources |

Schema recovery is an exceptional procedure, not a normal installation requirement. See `references/shared/schema-recovery.md` for exact sources and verification steps.

## Microsoft Power BI authoring tools

Install Microsoft's **powerbi-authoring** bundle through your AI host's supported plugin flow where available. It should provide the report workflow (`powerbi-report-cli`) and model workflow (`semantic-model-authoring`). Keep official Microsoft files separate and unmodified.

Use the [official Microsoft Fabric Skills repository](https://github.com/microsoft/skills-for-fabric) for current host-specific setup and [MCP configuration](https://github.com/microsoft/skills-for-fabric/blob/main/mcp-setup/README.md). Do not assume a Copilot or Claude plugin command works unchanged in Codex.

If the plugin flow is unavailable, the official repository also documents Agent Package Manager installation for Codex and other targets. Follow its current instructions, including shared-reference and MCP dependencies; copying an isolated Microsoft `SKILL.md` may leave those dependencies missing.

For the report CLI, Microsoft's authoring instructions use:

```powershell
npm install -g @microsoft/powerbi-report-authoring-cli@latest
powerbi-report-author --version
```

Run installation commands only when setting up those dependencies. This ZoomCharts skill does not run them automatically. Record the version used when reporting a problem. Preview/bridge, model and service workflows may have additional dependencies specified by Microsoft.

The ZoomCharts Python lookup and planning helpers use Python's standard library and local sibling modules; those paths do not require a separate pip installation. Other tasks, such as reading Excel files, can require additional host-provided tools or libraries. The Node PBIR validator also uses the installed Microsoft CLI package and its validation dependencies; Node alone is insufficient.

## Claude Code desktop

Install the complete skill at `~/.claude/skills/zoomcharts-powerbi/` or `<project>/.claude/skills/zoomcharts-powerbi/`; see [installation](INSTALL.md#claude-code-desktop). Use the built-in HTML Browser preview for illustrated cards and wireframes. Cards offer copy-selection when direct messaging is unavailable; clipboard denial leaves selectable text for manual copy. The user must paste and send the choice in chat. See the distributed [host presentation guidance](zoomcharts-powerbi/references/shared/host-presentation.md) for verification and supported fallbacks.

Configure Microsoft's separate `powerbi-authoring` plugin and semantic-model MCP tools in Claude Code using its current official host-specific setup. An existing Codex installation or authenticated connection does not configure Claude. Check the actual CLI, file/model access and preview capabilities; keep Microsoft plugin files unmodified. Windows remains necessary for local Power BI Desktop work. This preview support is not end-to-end certification of Claude Desktop authoring.

## Platforms and other AI applications

Windows is needed for the Power BI Desktop portions of this workflow. On macOS/Linux, compatible skill hosts can read guidance and run applicable portable helpers, but cannot provide the local Windows Desktop workflow simply by installing this folder.

Other agent-skill-compatible AI applications may load these files. Full compatibility is unverified: check their skill discovery rules, script execution, tool integration, data access, HTML/image display and Power BI host support. Tool names and integrations can differ from Codex. Ordinary file upload into a chat is not an end-to-end installation.

For Desktop work, use the recipient's supported host/UI workflow to preserve unsaved reports and release native capture resources. No separate personal lifecycle skill or authenticated session from another computer is required.

## Data, network and permissions

- Supply the actual dataset or an authorized model connection and document its business meaning. Keep data and credentials outside the skill repository.
- Allow access to the official documentation, schema and visual acquisition sources required for the selected operation. Lookup snapshots are useful offline, but do not prove current runtime behavior.
- Acquire new ZoomCharts runtime visuals from official Microsoft AppSource according to the skill's acquisition guidance. Bundled metadata, images and examples are not visual binaries.
- Use each recipient's own credentials and least required workspace permissions. Install the skill independently of connecting accounts.
- Authorizing local work does not authorize publishing, purchases, tenant-wide changes or discarding unsaved reports.

## Licensing

Check current [ZoomCharts licensing](https://www.zoomcharts.com/en/microsoft-power-bi-custom-visuals/pricing/) for the intended authors, viewers and distribution. Microsoft access rights are separate. Do not assume a preview grants production rights or promise a suite-wide trial duration. Missing license credentials alone need not prevent initial planning or authoring; report any actual enforced restriction.

This skill accompanies a ZoomCharts Drill Down Visuals license. Noncommercial sharing of complete, unchanged copies is permitted with the notices and terms included. Commercial distribution, resale, sublicensing, modification and distribution of modified copies require prior written consent from ZoomCharts. These restrictions apply to the skill itself and do not prohibit commercial reports within applicable product licenses. See [Copyright and permitted use](zoomcharts-powerbi/SKILL.md#copyright-and-permitted-use); third-party materials retain their respective licenses.
