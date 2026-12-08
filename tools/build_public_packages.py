#!/usr/bin/env python3
"""Build the public Epoch listing packages from the shared plugin assets."""

import argparse
import json
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plugins" / "epoch-dev"
PRODUCTION_API_ORIGIN = "https://api.epoch.trade"
MCP_URL = f"{PRODUCTION_API_ORIGIN}/v1/mcp"
HOMEPAGE = "https://www.epoch.trade/products/agents"
DESCRIPTION = "Quantitative market research with results you can trace and rerun."
INTRO = (
    "Ask a market question in plain English. Epoch builds the study and computes "
    "the results from market data. Open saved answers, inspect result tables, or "
    "rerun a study for a different period. Sign in with your Epoch account."
)
ICON = "assets/epoch-icon.png"
SKILL = "skills/epoch-research/SKILL.md"


def build_package(output: Path, manifest_path: str, mcp_path: str) -> None:
    manifest = json.loads((SOURCE / manifest_path).read_text(encoding="utf-8"))
    manifest.update(name="epoch", description=DESCRIPTION, homepage=HOMEPAGE)
    if manifest_path == "plugin.json":
        interface = manifest["extensions"]["com.openai"]["interface"]
        interface.update(displayName="Epoch", shortDescription=DESCRIPTION, longDescription=INTRO)
    else:
        manifest["displayName"] = "Epoch"
        manifest["repository"] = "https://github.com/EPOCHDevs/EpochAgentPlugin"
        manifest.pop("icon", None)

    mcp = json.loads((SOURCE / mcp_path).read_text(encoding="utf-8"))
    mcp["mcpServers"]["epoch"]["url"] = MCP_URL
    if mcp_path == "mcp.json":
        # OpenAI's upload format extends the portable MCP manifest with OAuth settings.
        mcp["mcpServers"]["epoch"]["extensions"] = {"com.openai": {"auth": {
            "type": "oauth",
            "authorizationUrl": f"{PRODUCTION_API_ORIGIN}/oauth/authorize",
            "tokenUrl": f"{PRODUCTION_API_ORIGIN}/oauth/token",
            "registrationUrl": f"{PRODUCTION_API_ORIGIN}/oauth/register",
            "client": {"mode": "dcr"},
            "baseScopes": ["read", "research", "execute", "files:write", "space:write"],
        }}}
    for path, document in ((manifest_path, manifest), (mcp_path, mcp)):
        target = output / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")

    icon_path = ICON if manifest_path == "plugin.json" else ".claude-plugin/icon.png"
    for source, destination in ((ICON, icon_path), (SKILL, SKILL)):
        target = output / destination
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE / source, target)
    shutil.copyfile(ROOT / "distribution" / "LICENSE", output / "LICENSE")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the listing packages")
    output = parser.parse_args().output
    output.mkdir(parents=True)

    codex = output / "codex"
    build_package(codex, "plugin.json", "mcp.json")
    with ZipFile(output / "epoch-codex.zip", "x") as archive:
        for path in ("plugin.json", "mcp.json", "LICENSE", ICON, SKILL):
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
