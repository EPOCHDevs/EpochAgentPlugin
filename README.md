# Epoch Agent Plugin

Install Epoch DEV from a marketplace in Codex or Claude Code. The plugin connects to the existing EpochAI MCP server and uses Epoch’s existing Portal sign-in.

## Codex

```bash
codex plugin marketplace add EPOCHDevs/EpochAgentPlugin --ref dev
codex plugin add epoch-dev@epoch-dev-plugins
```

Use the plugin’s Connect action if sign-in is requested. Approve access in the DEV Portal and return to Codex. Open a new session and use `/mcp` to verify the plugin’s Epoch server is available.

## Claude Code

```bash
claude plugin marketplace add EPOCHDevs/EpochAgentPlugin#dev
claude plugin install epoch-dev@epoch-dev-plugins
```

In a new Claude Code session, open `/mcp`, select the plugin’s Epoch server, and authenticate. Approve access in the DEV Portal and return to Claude Code.

## DEV acceptance

Run scenario MC21 in both clients using a fresh connection. Check the installed version, Portal consent, return to the client, and the Epoch tools available in a fresh session. Record the two results separately. Setup requires no research request.

The marketplace packages currently target the hosted DEV deployment. The stable public endpoint is tracked in [ENG-2521](https://linear.app/epoch-inc/issue/ENG-2521).
