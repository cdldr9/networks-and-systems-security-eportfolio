"""Read a trusted Windows PE as data and triage its static artefacts."""
import argparse
import hashlib
import ipaddress
import json
import re
from importlib.metadata import version
from pathlib import Path
from platform import python_version

import pefile
import yara

RULE = """
rule ContainsHTTP {
    strings: $marker = "http"
    condition: $marker
}
"""
URL = re.compile(r'https?://[^\s"\'<>]+', re.I)
IPV4 = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")


def triage(path):
    data = path.read_bytes()
    hashes = {
        name: hashlib.new(name, data, usedforsecurity=(name == "sha256")).hexdigest()
        for name in ("md5", "sha1", "sha256")
    }
    changed = bytes([data[0] ^ 1]) + data[1:]
    assert hashlib.sha256(changed).hexdigest() != hashes["sha256"]

    strings = [item.decode("ascii") for item in re.findall(rb"[ -~]{4,}", data)]
    wide_strings = [item.decode("utf-16le") for item in re.findall(rb"(?:[ -~]\x00){4,}", data)]
    urls, ips = set(), set()
    for item in strings + wide_strings:
        urls.update(match.rstrip(".,);]") for match in URL.findall(item))
        for match in IPV4.findall(item):
            try:
                ips.add(str(ipaddress.IPv4Address(match)))
            except ipaddress.AddressValueError:
                continue

    with pefile.PE(data=data, fast_load=True) as executable:
        executable.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
        imports = {
            dll.dll.decode("ascii", errors="replace"): [
                imp.name.decode("ascii", errors="replace") if imp.name else f"ordinal {imp.ordinal}"
                for imp in dll.imports[:5]
            ]
            for dll in getattr(executable, "DIRECTORY_ENTRY_IMPORT", [])
        }
        entry = hex(executable.OPTIONAL_HEADER.AddressOfEntryPoint)
        base = hex(executable.OPTIONAL_HEADER.ImageBase)

    rules = yara.compile(source=RULE)
    assert rules.match(data=b"contains http for documentation")
    assert not rules.match(data=b"ordinary text")
    return {
        "python": python_version(), "pefile": version("pefile"), "yara": version("yara-python"),
        "sample": path.name, "bytes": len(data), "hashes": hashes,
        "one_bit_change_sha256": hashlib.sha256(changed).hexdigest(), "entry_point_rva": entry,
        "preferred_image_base": base, "dlls_and_first_five_imports": imports,
        "ascii_strings": len(strings), "utf16le_strings": len(wide_strings),
        "first_ten_ascii_strings": strings[:10],
        "candidate_urls": sorted(urls)[:30], "candidate_ipv4": sorted(ips)[:30],
        "unique_url_count": len(urls), "unique_ipv4_count": len(ips),
        "yara_matches": [match.rule for match in rules.match(data=data)],
        "yara_positive_and_negative_controls": "passed",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pe", type=Path)
    print(json.dumps(triage(parser.parse_args().pe), indent=2))
