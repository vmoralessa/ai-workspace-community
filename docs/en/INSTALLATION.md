# Installation and first run

AI Workspace Community 0.1.3 is a source preview. There is no approved public directory listing yet. The following installation routes follow OpenAI's documentation; this candidate has not yet been exercised in a second account.

## 1. Requirements

Basic needs a compatible account and interface for plugins or skills. No personal GitHub repository, Codex, server, paid API or computer access is required. Optional features depend on actual account permissions. Advanced requires only the justified tools for the project and their own verified target preflight.

## 2. Obtain the package

[Download the 0.3.0 ZIP](../../downloads/ai-workspace-community-0.3.0.zip) | [SHA-256](../../downloads/ai-workspace-community-0.3.0.zip.sha256). If your host accepts ZIP uploads, no Python or extraction is required. The following source packaging steps are optional.

On the repository home page select Code > Download ZIP. Extract into a fresh directory. The plugin is at `plugins/ai-workspace-community/`; it contains `plugin.json`, two skills and the bundled reference files for Basic. Optional adapters are outside the plugin.

If Python is available, package the plugin from the extracted repository root:

```sh
cd plugins
python -m zipfile -c ../ai-workspace-community-0.3.0.zip ai-workspace-community
python -m zipfile -l ../ai-workspace-community-0.3.0.zip
```

Use `python3` if that is how Python is invoked on your system. Check that the archive contains one plugin folder with its manifest, skills and references; exclude .git, local settings, receipts and user data. Review source and provenance before executing any downloaded files. Packaging is not installation.

## 3. Choose an installation route

### ChatGPT workspace with upload permission

Where the feature and permissions are available, an eligible owner or administrator can open the workspace admin console, navigate to Plugins, choose Add and upload the ZIP. Inspect the saved version, contents and availability policies; install or enable it according to your workspace controls.

[Plugins in ChatGPT — official help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

### Personal account or no direct upload option

If Plugin Creator is available, select it in the directory and supply the sanitized package or source files to create a private copy. Request preservation of the two skills, protocol, references and isolation rules without extra apps or servers. Inspect the resulting files and verify actual registration or installation. Private import of 0.1.2 and the private update to 0.1.3 with exact nine-file readback were verified in one account; fresh-conversation functional loading of 0.1.3 and other-account compatibility remain pending. Attaching a ZIP is not itself installation, and import availability varies. See [current technical readiness](../../READINESS.md).

If no compatible route is available, evaluate the methodology by reading its protocol and guide in an authorized chat. This is not plugin installation and does not establish native skill loading. Do not expand permissions merely to force setup.

### ChatGPT Desktop / Codex: local source

This repository includes a native marketplace at .agents/plugins/marketplace.json. If your CLI supports the documented command, register the source with codex plugin marketplace add vmoralessa/ai-workspace-community --ref main. Review its revision and catalogue, restart the desktop app when applicable and select AI Workspace Community from that source. Marketplace registration is not proof of installation or execution. Remove it using the native control or codex plugin marketplace remove aiws-community after confirming the source. Do not grant global trust by default. This route remains untested in another account.

[Package your plugin and local marketplaces — OpenAI Developers](https://developers.openai.com/plugins/build/plugins)

### Public directory

GitHub publication is not ChatGPT/Codex directory approval. There is no public Community install link until an approved listing exists. See [publication status](../../PUBLICATION.md).

## 4. First verification

Run native setup after installation if offered. Alternatively:

Open a new conversation, explicitly select AI Workspace Community and ask:

> Start a fictional training project. Use synthetic data only. Read the bundled protocol and catalogue, check scope, choose the smallest sufficient team and return AIWS-BOOTSTRAP/1. No external writes or installations.

Check the protocol version, goal, roles, actually available tools, permissions and next action. READY means preflight only; HOLD means evidence or a necessary capability is missing. If bundled references cannot be read, HOLD_DOCUMENTATION is correct. Text saying READY is not proof of installation: verify actual skill loading wherever the host exposes that evidence.

## 5. Activation and maintenance

Explicitly select the plugin again in an authorized project as appropriate. For updates, retain the previous version, review source changes and retest affected capabilities. Follow the host's supported update mechanism for the installation route. Do not mix project data or automatically replace an existing private plugin. Use native disable/remove controls and keep consumer receipts in their own authorized storage. Optional adapters have a separate lifecycle.

Continue with the [user guide](USER-GUIDE.md). Target-account acceptance cases are in [VALIDATION.md](../../VALIDATION.md).

For 0.1.3, the private plugin was updated and all nine source files matched readback. A fresh conversation must verify the new §3b and behavior; a stored release is not proof of effective loading. Existing directory and Advanced gates remain unchanged.

After first use, see [practical cases](USE-CASES.md) and [FAQ](FAQ.md). If independent execution is needed, follow the [Advanced guide](ADVANCED.md); it is not a Basic requirement.

## 0.3.0 distribution status

**Current distribution — 0.3.0 source preview (2026-12-01).** Private plugin publication confirmed; 9/9 source files match the immutable release revision `ea137e7d8862414a36880af2b461bc4313c20035`. Scheduled read-only regression `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001` completed with 5/5 reported controls (four synthetic decisions and an actual HTTP 404), 5/5 exact source documents and zero external effects. Native skill inventory was empty. Pinned documentary recovery is validated only for this bounded use; native scheduled plugin availability, independent-account activation, technical isolation and live Advanced remain unverified. No public-directory approval or permission expansion.
