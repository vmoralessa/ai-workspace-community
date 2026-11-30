# Installation and first run

AI Workspace Community 0.1.0 is a source preview. There is no approved public directory listing yet. The following installation routes follow OpenAI's documentation; this candidate has not yet been exercised in a second account.

## 1. Requirements

Basic needs a compatible account and interface for plugins or skills. No personal GitHub repository, Codex, server, paid API or computer access is required. Optional features depend on actual account permissions. Advanced requires only the justified tools for the project and their own verified target preflight.

## 2. Obtain the package

On the repository home page select Code > Download ZIP. Extract into a fresh directory. The plugin is at `plugins/ai-workspace-community/`; it contains `plugin.json`, two skills and the bundled reference files for Basic. Optional adapters are outside the plugin.

If Python is available, package the plugin from the extracted repository root:

```sh
cd plugins
python -m zipfile -c ../ai-workspace-community-0.1.0.zip ai-workspace-community
python -m zipfile -l ../ai-workspace-community-0.1.0.zip
```

Use `python3` if that is how Python is invoked on your system. Check that the archive contains one plugin folder with its manifest, skills and references; exclude .git, local settings, receipts and user data. Review source and provenance before executing any downloaded files. Packaging is not installation.

## 3. Choose an installation route

### ChatGPT workspace with upload permission

Where the feature and permissions are available, an eligible owner or administrator can open the workspace admin console, navigate to Plugins, choose Add and upload the ZIP. Inspect the saved version, contents and availability policies; install or enable it according to your workspace controls.

[Plugins in ChatGPT — official help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

### Personal account or no direct upload option

If Plugin Creator is available, select it in the directory and supply the sanitized package or source files to create a private copy. Request preservation of the two skills, protocol, references and isolation rules without extra apps or servers. Inspect the resulting files and verify actual registration or installation. This route remains a target-account test for Community; attaching a ZIP is not itself installation, and import availability varies.

If no compatible route is available, evaluate the methodology by reading its protocol and guide in an authorized chat. This is not plugin installation and does not establish native skill loading. Do not expand permissions merely to force setup.

### ChatGPT Desktop / Codex: local source

OpenAI documents repository or personal local marketplaces. In a test copy, configure the local catalogue using the official format and point it to the plugin directory rather than the source repository root. Use Plugin Creator or the documented local-marketplace configuration, then install from the local source in a compatible interface. This candidate does not include a preconfigured marketplace. Do not change global configuration or grant repository trust by default.

[Package your plugin and local marketplaces — OpenAI Developers](https://developers.openai.com/plugins/build/plugins)

### Public directory

GitHub publication is not ChatGPT/Codex directory approval. There is no public Community install link until an approved listing exists. See [publication status](../../PUBLICATION.md).

## 4. First verification

Open a new conversation, explicitly select AI Workspace Community and ask:

> Start a fictional training project. Use synthetic data only. Read the bundled protocol and catalogue, check scope, choose the smallest sufficient team and return AIWS-BOOTSTRAP/1. No external writes or installations.

Check the protocol version, goal, roles, actually available tools, permissions and next action. READY means preflight only; HOLD means evidence or a necessary capability is missing. If bundled references cannot be read, HOLD_DOCUMENTATION is correct. Text saying READY is not proof of installation: verify actual skill loading wherever the host exposes that evidence.

## 5. Activation and maintenance

Explicitly select the plugin again in an authorized project as appropriate. For updates, retain the previous version, review source changes and retest affected capabilities. Follow the host's supported update mechanism for the installation route. Do not mix project data or automatically replace an existing private plugin. Use native disable/remove controls and keep consumer receipts in their own authorized storage. Optional adapters have a separate lifecycle.

Continue with the [user guide](USER-GUIDE.md). Target-account acceptance cases are in [VALIDATION.md](../../VALIDATION.md).
