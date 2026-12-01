"""Offline file integrity, signature triage and synthetic containment exercise."""
import csv
import hashlib
import random
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

SIGNATURES = ("eval(", "base64.b64decode", "socket.connect", "exec(", "import os")


def snapshot(directory):
    rows = {}
    for path in sorted(directory.iterdir()):
        if path.is_file() and not path.is_symlink():
            with path.open("rb") as stream:
                rows[path.name] = hashlib.file_digest(stream, "sha256").hexdigest()
    return rows


def save_baseline(hashes, output):
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with output.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("filename", "sha256", "snapshot_utc"))
        writer.writerows((name, digest, timestamp) for name, digest in hashes.items())


def load_baseline(path):
    with path.open(newline="") as stream:
        return {row["filename"]: row["sha256"] for row in csv.DictReader(stream)}


def compare(before, after):
    return {
        "added": sorted(after.keys() - before.keys()),
        "deleted": sorted(before.keys() - after.keys()),
        "modified": sorted(name for name in before.keys() & after.keys() if before[name] != after[name]),
    }


def signature_matches(text):
    return [pattern for pattern in SIGNATURES if re.search(re.escape(pattern), text)]


def infections(seed, attempts, segmented):
    rng = random.Random(seed)
    infected = {0}
    curve = [1]
    for _ in range(8):
        newly_infected = set()
        for host in sorted(infected):
            segment_start = (host // 20) * 20
            candidates = range(segment_start, segment_start + 20) if segmented else range(100)
            for _ in range(attempts):
                contact = rng.choice(candidates)
                if contact % 5 != 4:
                    newly_infected.add(contact)
        infected.update(newly_infected)
        curve.append(len(infected))
    return curve


def outbound_alerts(events, threshold):
    # Each input row is a synthetic observation for a single one-minute bucket.
    counts = Counter((minute, host) for minute, host in events)
    return sorted((minute, host, count) for (minute, host), count in counts.items() if count > threshold)


def main():
    with TemporaryDirectory() as temporary:
        directory = Path(temporary)
        (directory / "config.txt").write_text("mode=read\n")
        (directory / "remove.txt").write_text("obsolete\n")
        (directory / "keep.txt").write_text("steady\n")
        before = snapshot(directory)
        output = Path(__file__).resolve().parent / "evidence" / "file_baseline.csv"
        save_baseline(before, output)
        (directory / "config.txt").write_text("mode=edit\n")
        (directory / "remove.txt").unlink()
        (directory / "added.txt").write_text("new file\n")
        saved_baseline = load_baseline(output)
        assert saved_baseline == before
        changes = compare(saved_baseline, snapshot(directory))
        assert changes == {"added": ["added.txt"], "deleted": ["remove.txt"], "modified": ["config.txt"]}
        print("PASS same-size edit, deletion and addition:", changes)

    teaching_text = "These literal examples include " + " and ".join(SIGNATURES)
    assert signature_matches(teaching_text) == list(SIGNATURES)
    assert signature_matches("ordinary text") == []
    print("PASS benign text triggers all listed signatures, clean control triggers none")

    for name, attempts, segmented in (("baseline", 2, False), ("double contact", 4, False),
                                       ("segmented", 4, True)):
        runs = [infections(seed, attempts, segmented) for seed in range(30)]
        assert all(all(a <= b for a, b in zip(run, run[1:])) for run in runs)
        if segmented:
            assert all(max(run) <= 16 for run in runs)
        means = [round(sum(column) / len(column), 1) for column in zip(*runs)]
        print(f"{name}: mean infected per round across 30 seeds = {means}")

    events = [(0, "workstation")]*3 + [(0, "batch-backup")]*6 + [(0, "anomaly-fixture")]*9
    events += [(1, "anomaly-fixture")]*5
    alerts = outbound_alerts(events, threshold=5)
    assert alerts == [(0, "anomaly-fixture", 9), (0, "batch-backup", 6)]
    print("PASS threshold and minute boundaries:", alerts)
    print("The legitimate backup is a false positive for this simple threshold.")
    print("PASS wrote and reloaded SHA-256 file baseline CSV")


if __name__ == "__main__":
    main()
