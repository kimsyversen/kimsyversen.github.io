"""Rebuild the interactive design without touching the working tree."""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PAGE = "mcp-governance-microsoft-interactive"
BUILDER = "scripts/build-mcp-governance-interactive.py"


with TemporaryDirectory() as directory:
    work = Path(directory)
    # The shared builder reads its base template and the original ASCII diagrams.
    for pattern in ("scripts/*.py", "wip/enterprise-ai-agent-governance-summary.html",
                    "mcp-governance-microsoft.figure-*.txt", PAGE + ".factcheck.md"):
        for source in ROOT.glob(pattern):
            target = work / source.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)

    subprocess.run([sys.executable, "-I", BUILDER], cwd=work, check=True)
    for suffix in (".html", ".factcheck.md", ".evidence.md"):
        name = PAGE + suffix
        if (work / name).read_bytes() != (ROOT / name).read_bytes():
            sys.exit(f"{name} differs from the output of {BUILDER}")
    print("Interactive MCP HTML, fact check and evidence match byte for byte.")
