"""Publish only the citation table. Keep the review history in the ledger."""
from pathlib import Path


def public_sources(page, notes):
    evidence = notes.with_name(notes.name.replace(".factcheck.md", ".evidence.md"))
    ledger = notes.read_text(encoding="utf-8")
    start = ledger.index("| Id | Quote | Source | Page date | Design |")
    end = ledger.index("<!-- End source quotes -->", start)
    evidence.write_text("# Source quotes\n\n" + ledger[start:end], encoding="utf-8")
    return (page.replace(notes.name, evidence.name)
            .replace("Sources and review notes: <a ", "<a ")
            .replace(">fact check</a>.", ">Source quotes</a>")
            .replace("now open the fact check file", "open the source table"))


if __name__ == "__main__":
    for notes in Path(__file__).resolve().parents[1].glob("mcp-governance-microsoft*.factcheck.md"):
        page = notes.with_name(notes.name.replace(".factcheck.md", ".html"))
        page.write_text(public_sources(page.read_text(), notes), encoding="utf-8")
