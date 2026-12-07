#!/usr/bin/env python3
"""Build the public Epoch listing packages from the shared plugin assets."""

import argparse
import json
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plugins" / "epoch-dev"
MCP_URL = "https://api.epoch.trade/v1/mcp"
HOMEPAGE = "https://www.epoch.trade/products/agents"
DESCRIPTION = "Research markets and work with saved Epoch studies."
INTRO = (
    "Ask a market question, open a saved answer, or run an existing study for "
    "new dates. Sign in with your Epoch account."
)
ASSETS = ("assets/epoch-icon.png", "skills/epoch-research/SKILL.md")


def build_package(output: Path, manifest_path: str, mcp_path: str) -> None:
    manifest = json.loads((SOURCE / manifest_path).read_text(encoding="utf-8"))
    manifest.update(name="epoch", description=DESCRIPTION, homepage=HOMEPAGE)
    if manifest_path == "plugin.json":
        interface = manifest["extensions"]["com.openai"]["interface"]
        interface.update(displayName="Epoch", longDescription=INTRO)
    else:
        manifest["displayName"] = "Epoch"
        manifest["repository"] = "https://github.com/EPOCHDevs/EpochAgentPlugin"

    mcp = json.loads((SOURCE / mcp_path).read_text(encoding="utf-8"))
    mcp["mcpServers"]["epoch"]["url"] = MCP_URL
    if mcp_path == "mcp.json":
        # OpenAI's upload format extends the portable MCP manifest with OAuth settings.
        mcp["mcpServers"]["epoch"]["extensions"] = {"com.openai": {"auth": {
            "type": "oauth", "client": {"mode": "dcr"}, "baseScopes": ["read", "research", "execute"],
        }}}
    for path, document in ((manifest_path, manifest), (mcp_path, mcp)):
        target = output / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")

    for path in ASSETS:
        target = output / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE / path, target)
    shutil.copyfile(ROOT / "distribution" / "LICENSE", output / "LICENSE")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the listing packages")
    output = parser.parse_args().output
    output.mkdir(parents=True)

    codex = output / "codex"
    build_package(codex, "plugin.json", "mcp.json")
    with ZipFile(output / "epoch-codex.zip", "x") as archive:
        for path in ("plugin.json", "mcp.json", "LICENSE", *ASSETS):
            archive.writestr(ZipInfo(path), (codex / path).read_bytes(), ZIP_DEFLATED)

    claude = output / "claude"
    build_package(claude, ".claude-plugin/plugin.json", ".mcp.json")
    (claude / "README.md").write_text(
        f"# Epoch\n\n{INTRO}\n\n"
        "Add Epoch from Claude’s directory with the same Claude account you use "
        "in Claude Code. Connect Epoch when prompted, then ask Claude to compare "
        "the monthly returns of two assets or open the link to a saved Epoch answer.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
