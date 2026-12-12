"""Reproduce QA for the offline Capstone diagnostic demo."""
import argparse
import base64
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.request import urlopen

from jsonschema import Draft202012Validator

SOURCE_ROOT = (
    "https://raw.githubusercontent.com/Nikeka-git/android-fs-ml-research/"
    "2c061920fa6c909d3471823055d7f781fee73a1a/"
)
FIXTURE_ROOT = (
    "https://raw.githubusercontent.com/google/syzkaller/"
    "abce12164965bc4439aad38d787d980496e3f106/pkg/report/testdata/linux/report/"
)
REPORT_IDS = (53, 456, 386)
TITLE = re.compile(r"TITLE:\s*(\S.*)")
FS_MARKER = re.compile(r"\b(ext4|f2fs)(?=\b|_)", re.I)
REQUIRED_FIELDS = ("cve_id", "description", "cvss_score")


def classify(report_id, payload):
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        return [report_id, None, None, "unsupported"]
    title, sep, body = text.partition("\n")
    if not text.strip():
        return [report_id, None, None, "empty"]
    match = TITLE.fullmatch(title.rstrip("\r"))
    if not match:
        return [report_id, None, None, "unsupported"]
    if not sep or not body.strip():
        return [report_id, None, None, "incomplete"]
    marker = FS_MARKER.search(match[1])
    category = {"ext4": "ext4", "f2fs": "F2FS"}[marker[1].lower()] if marker else "none"
    return [report_id, category, title.rstrip("\r"), "processed"]


def run_qa(inputs):
    fixtures = {f["id"]: base64.b64decode(f["b64"], validate=True) for f in inputs["fixtures"]}
    records = inputs["manifest"]["records"]
    hashes = [
        (r["report_id"], len(fixtures[r["report_id"]]) == r["bytes"],
         hashlib.sha256(fixtures[r["report_id"]]).hexdigest() == r["sha256"])
        for r in records
    ]
    assert len(fixtures) == len(records) == 12 and all(size and sha for _, size, sha in hashes)

    expected = {
        53: [53, "ext4", "TITLE: memory leak in ext4_mb_init", "processed"],
        456: [456, "F2FS", "TITLE: UBSAN: undefined-behaviour in f2fs_fill_super", "processed"],
        386: [386, "none", "TITLE: INFO: task hung in exit_aio", "processed"],
        "empty": ["empty", None, None, "empty"],
        "incomplete": ["incomplete", None, None, "incomplete"],
        "unsupported": ["unsupported", None, None, "unsupported"],
        "invalid-utf8": ["invalid-utf8", None, None, "unsupported"],
    }
    cases = {i: fixtures[i] for i in REPORT_IDS}
    cases.update({
        "empty": b"",
        "incomplete": b"TITLE: filesystem notice\n",
        "unsupported": b"generic note\nbody\n",
        "invalid-utf8": b"\xff",
    })
    assert len(cases) == len(expected)
    demo = []
    for report_id, payload in cases.items():
        valid_id = json.dumps(report_id)
        cmd = [sys.executable, __file__, "--classify", valid_id]
        first = subprocess.run(cmd, input=payload, check=True, capture_output=True).stdout
        second = subprocess.run(cmd, input=payload, check=True, capture_output=True).stdout
        actual = json.loads(first)
        wanted = expected[report_id]
        assert actual == wanted
        assert first == second
        demo.append({"expected": wanted, "actual": actual, "identical": True})

    schema = inputs["projection"]
    assert set(REQUIRED_FIELDS) == set(schema["required"])
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    good = {"cve_id": "CVE-2026-999999", "description": "Synthetic QA entry", "cvss_score": 5.0}
    schema_cases = [
        ("valid", good, True),
        ("missing description", {k: v for k, v in good.items() if k != "description"}, False),
        ("score > 10", {**good, "cvss_score": 10.1}, False),
        ("string score", {**good, "cvss_score": "5.0"}, False),
        ("invalid CVE id", {**good, "cve_id": "invalid"}, False),
        ("unknown score", {**good, "cvss_score": None}, True),
    ]
    schema_results = [(name, want, validator.is_valid(row)) for name, row, want in schema_cases]
    assert all(want == got for _, want, got in schema_results)
    return {"integrity": hashes, "demo": demo, "schema": schema_results}


def get_bytes(url):
    with urlopen(url, timeout=15) as response:
        return response.read()


def download_inputs():
    manifest = json.loads(get_bytes(SOURCE_ROOT + "data/diagnostic-texts/manifest.json"))
    schema = json.loads(get_bytes(SOURCE_ROOT + "data/schema.json"))
    projection = {
        "type": schema["type"],
        "properties": {field: schema["properties"][field] for field in REQUIRED_FIELDS},
        "required": [field for field in schema["required"] if field in REQUIRED_FIELDS],
    }
    fixtures = []
    for record in manifest["records"]:
        report_id = record["report_id"]
        assert isinstance(report_id, int)
        payload = get_bytes(FIXTURE_ROOT + str(report_id))
        fixtures.append({"id": report_id, "b64": base64.b64encode(payload).decode("ascii")})
    return {"manifest": manifest, "fixtures": fixtures, "projection": projection}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", type=Path)
    parser.add_argument("--classify", metavar="REPORT_ID_JSON")
    args = parser.parse_args()
    if args.classify is not None:
        print(json.dumps(classify(json.loads(args.classify), sys.stdin.buffer.read()), ensure_ascii=True))
    else:
        inputs = (
            json.loads(args.inputs.read_text(encoding="utf-8")) if args.inputs else download_inputs()
        )
        print(json.dumps(run_qa(inputs), indent=2))


if __name__ == "__main__":
    main()
