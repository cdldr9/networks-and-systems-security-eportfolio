"""Check defensive controls in a local source fixture and inspect saved report HTML."""
import argparse
import html
import json
import sqlite3
from html.parser import HTMLParser
from pathlib import Path

HEADERS = {
    "Content-Type": "text/html; charset=utf-8",
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
    "X-Content-Type-Options": "nosniff",
}


def list_notes(database, owner):
    return database.execute("SELECT content FROM notes WHERE owner = ?", (owner,)).fetchall()


def render_note(note):
    return "<p>" + html.escape(note, quote=True) + "</p>"


class ReportParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = 0
        self.has_title = False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows += 1
        if tag == "title":
            self.has_title = True


def inspect_report(path):
    parser = ReportParser()
    with path.open(encoding="utf-8") as stream:
        while chunk := stream.read(8192):
            parser.feed(chunk)
    parser.close()
    return {"has_title": parser.has_title, "table_rows": parser.rows}


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--report", type=Path, help="Inspect a previously saved, authorised HTML report")
    report = args.parse_args().report
    if report:
        print(json.dumps(inspect_report(report), indent=2))
        return

    with sqlite3.connect(":memory:") as database:
        database.execute("CREATE TABLE notes (owner TEXT, content TEXT)")
        database.executemany("INSERT INTO notes VALUES (?, ?)", [
            ("O'Connor", "Tea & biscuits <large>"), ("another owner", "other record"),
        ])
        notes = list_notes(database, "O'Connor")
        assert notes == [("Tea & biscuits <large>",)]
        assert list_notes(database, "different owner") == []
    print("PASS parameter binding handled apostrophe and preserved row filtering")
    rendered = render_note(notes[0][0])
    assert rendered == "<p>Tea &amp; biscuits &lt;large&gt;</p>"
    print("PASS HTML context rendered special characters as text:", rendered)
    assert HEADERS["X-Content-Type-Options"] == "nosniff"
    assert "frame-ancestors 'none'" in HEADERS["Content-Security-Policy"]
    print("PASS defensive header values in local configuration")

    output = Path(__file__).resolve().parent / "evidence" / "defensive_review.html"
    output.write_text("""<!doctype html>
<html lang="en"><meta charset="utf-8"><title>Week 05 defensive review</title>
<h1>Week 05 defensive source review</h1>
<p>Source-level tests of a local SQLite and HTML fixture.</p>
<table><thead><tr><th scope="col">Control</th><th scope="col">Result</th></tr></thead>
<tbody>
<tr><th scope="row">SQL parameter binding</th><td>Passed</td></tr>
<tr><th scope="row">HTML text escaping</th><td>Passed</td></tr>
<tr><th scope="row">Header configuration</th><td>Passed</td></tr>
</tbody></table></html>
""", encoding="utf-8")
    assert inspect_report(output) == {"has_title": True, "table_rows": 4}
    print("PASS saved and parsed defensive_review.html")


if __name__ == "__main__":
    main()
