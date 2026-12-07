# Epoch Agent Plugin

Install Epoch DEV from a marketplace in Codex or Claude Code. The plugin connects to the existing EpochAI MCP server and uses Epoch’s existing Portal sign-in.

## Codex

```bash
codex plugin marketplace add EPOCHDevs/EpochAgentPlugin --ref dev
codex plugin add epoch-dev@epoch-dev-plugins
```

Use the plugin’s Connect action or run `codex mcp login epoch`. Approve access in the DEV Portal and return to Codex. Open a new session and use `/mcp` to verify the plugin’s Epoch server is available.

## Claude Code

```bash
claude plugin marketplace add EPOCHDevs/EpochAgentPlugin
claude plugin install epoch-dev@epoch-dev-plugins
```

In a new Claude Code session, open `/mcp` and authenticate the plugin’s Epoch server. The CLI equivalent is `claude mcp login 'plugin:epoch-dev:epoch'`. Approve access in the DEV Portal and return to Claude Code.

## DEV acceptance

Run scenario MC21 in both clients using a fresh connection. Check the installed version, Portal consent, return to the client, and the Epoch tools available in a fresh session. Record the two results separately. Setup requires no research request.

Version 0.1.0 installed from the private marketplace in clean Codex 0.170.0 and Claude Code 2.1.332 profiles. Both started OAuth and reached the existing DEV Portal consent route. Approval and post-sign-in tool discovery are the remaining MC21 checks.

The marketplace packages target the hosted DEV deployment. Both use the same Epoch mark from the Client Portal.

## Public distribution

Publish the customer listing as **Epoch** in the [ChatGPT and Codex Plugins Directory](https://developers.openai.com/plugins/deploy/submission) and [Anthropic’s directory](https://code.claude.com/docs/en/plugins/publish#submit-to-anthropics-directory).
The listings need a working public HTTPS MCP endpoint, Epoch Portal sign-in and review in both directories. The public API route is tracked in [ENG-2521](https://linear.app/epoch-inc/issue/ENG-2521).
Link the approved listings from the [Epoch MCP product page](https://www.epoch.trade/products/agents). The Anthropic submission also requires a distribution license.

Build the listing candidates from the shared Epoch icon and research skill.

```bash
python3 tools/build_public_packages.py /tmp/epoch-public-packages
claude plugin validate --strict /tmp/epoch-public-packages/claude
```

OpenAI uses `epoch-codex.zip`. The MCP manifest in that archive declares Epoch
OAuth with dynamic client registration as supported by the submission portal.
For Anthropic, stage the contents of `claude/` in the plugin directory of the
connected GitHub repository. Submit the hosted MCP server separately as a
connector. The packages include MIT terms for distributable plugin files and
reserve Epoch's branding. Anthropic can review a private repository with permission
and requires a public repository to publish. The listing reaches Claude Code
through account sync after installation from Claude’s directory.

Both packages use `https://api.epoch.trade/v1/mcp`.
Before submitting, verify that both clients can connect through the production
Portal, discover Epoch’s tools, and open a saved result.
