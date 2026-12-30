# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# NEURO-EVIDENCE-BENCH — actual maintained source provenance tests

"""Exercise native notices, exact sidecars and preservation of licensed bytes."""

import itertools
import json
import re
import subprocess
import sys
import tomllib
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path

import pytest

from bench_validation.provenance import validate_notice, validate_provenance
from tests.native_process import CHILD_SECONDS

REPOSITORY = Path(__file__).resolve().parents[1]
LAST_OF_2026 = datetime(2026, 12, 31, 23, 59, 59, tzinfo=UTC)
FIRST_OF_2027 = datetime(2027, 1, 1, tzinfo=UTC)
NOTICES = ("README.md", "tools/bench_validation/report.py", "repository-domain.json.license")


@pytest.fixture
def source_repository(tmp_path: Path) -> Path:
    """Create a real independent Git repository for finite provenance inputs.

    Parameters
    ----------
    tmp_path : Path
        Per-test directory on the Samsung working filesystem.

    Returns
    -------
    Path
        Actual Git repository, with no emulated command producer.
    """
    subprocess.run(
        ["git", "init", "-q", "-b", "main", str(tmp_path)], check=True, timeout=CHILD_SECONDS
    )
    return tmp_path


def test_actual_maintained_source_through_cli() -> None:
    """Accept the repository's real native notices and licensed source assets."""
    result = subprocess.run(
        [
            sys.executable,
            str(REPOSITORY / "tools/check_source_provenance.py"),
            "--root",
            str(REPOSITORY),
            "--json",
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=CHILD_SECONDS,
    )
    assert result.returncode == 0, result.stdout
    assert json.loads(result.stdout)["gate"] == "source_provenance"


def test_missing_repository_and_empty_source(tmp_path: Path, source_repository: Path) -> None:
    """Keep unavailable Git and empty maintained source as explicit failures."""
    assert validate_provenance(tmp_path / "missing").exit_code == 3
    report = validate_provenance(source_repository)
    assert report.exit_code == 2
    assert report.findings[0].code == "source.empty"


def test_json_needs_its_exact_regular_sidecar(source_repository: Path) -> None:
    """Refuse missing and malformed sidecars, and accept the actual notice bytes."""
    root = source_repository
    (root / "input.json").write_text('{"finite":true}')
    assert validate_provenance(root).findings[0].code == "file.unavailable"
    sidecar = root / "input.json.license"
    sidecar.write_text("incorrect ownership\n")
    assert "json.sidecar" in {item.code for item in validate_provenance(root).findings}
    sidecar.write_bytes((REPOSITORY / "repository-domain.json.license").read_bytes())
    assert validate_provenance(root).exit_code == 0


def test_conflicting_notice_and_invalid_source_encoding(source_repository: Path) -> None:
    """Refuse conflicting SPDX records and unrecognised binary source."""
    source = (REPOSITORY / "tools/bench_validation/report.py").read_bytes()
    (source_repository / "changed.py").write_bytes(source.replace(b"AGPL-3.0-or-later", b"MIT", 1))
    (source_repository / "binary.dat").write_bytes(b"\xff\xfe")
    report = validate_provenance(source_repository)
    assert {item.code for item in report.findings} == {"source.notice", "source.encoding"}


def test_licence_and_asset_mutation_are_refused(source_repository: Path) -> None:
    """Check licensed raw identities rather than trusting a filename or notice."""
    (source_repository / "LICENSE").write_text("replaced licence")
    target = source_repository / "docs/assets/anulum_logo.png"
    target.parent.mkdir(parents=True)
    target.write_bytes(b"replaced image")
    assert {item.code for item in validate_provenance(source_repository).findings} == {
        "licence.identity",
        "asset.identity",
    }


@pytest.mark.parametrize(
    "text",
    ["", "<!--\nvisible", "# SPDX-License-" + "Identifier: MIT\n", "<!--\n" + "text\n" * 8],
)
def test_markdown_notice_requires_invisible_exact_records(text: str) -> None:
    """Reject absent, visible, short and incorrectly terminated Markdown notices."""
    assert not validate_notice(text, markdown=True)


def test_project_purpose_line_is_required() -> None:
    """Reject a notice belonging to another project or missing a module purpose."""
    original = (REPOSITORY / "tools/bench_validation/report.py").read_text()
    assert validate_notice(original)
    assert not validate_notice(original.replace("# ", "", 7))
    assert not validate_notice(original.replace("NEURO-EVIDENCE-BENCH —", "OTHER —"))
    assert not validate_notice("\n".join(original.splitlines()[:6]))
    assert not validate_notice("\n".join(original.splitlines()[:6]) + "\n# NEURO-EVIDENCE-BENCH — ")


def test_invalid_invocation_stays_structured() -> None:
    """Keep common checker argument errors parseable without received text."""
    result = subprocess.run(
        [sys.executable, str(REPOSITORY / "tools/check_source_provenance.py"), "--bad"],
        capture_output=True,
        text=True,
        check=False,
        timeout=CHILD_SECONDS,
    )
    assert result.returncode == 4
    assert json.loads(result.stdout)["reasons"][0]["code"] == "cli.invalid"


@pytest.mark.parametrize("mutation", ["missing_contact", "noncanonical_dates", "duplicate_owner"])
def test_json_owner_records_match_canonical_commit_policy(
    source_repository: Path, mutation: str
) -> None:
    """Refuse real sidecars with obsolete or ambiguous owner records."""
    (source_repository / "input.json").write_text('{"finite":true}')
    sidecar = (REPOSITORY / "repository-domain.json.license").read_text()
    if mutation == "missing_contact":
        sidecar = sidecar.replace(" <protoscience@anulum.li>", "")
    elif mutation == "noncanonical_dates":
        sidecar = re.sub(r"(?m)^(SPDX-FileCopyrightText: 1996)-", r"\1–", sidecar)
    else:
        sidecar += (
            "SPDX-FileCopyrightText: 2020-2026 Miroslav Šotek <protoscience@anulum.li> (code)\n"
        )
    (source_repository / "input.json.license").write_text(sidecar)
    assert "json.sidecar" in {item.code for item in validate_provenance(source_repository).findings}


@pytest.mark.parametrize("mutation", [None, "visible", "conflicting"])
def test_actual_html_template_notice_through_cli(
    source_repository: Path, mutation: str | None
) -> None:
    """Validate actual template notices and refuse visible or conflicting ownership.

    Parameters
    ----------
    source_repository : Path
        Actual independent Git repository containing the template input.
    mutation : str or None
        Known invalid notice alteration, or the real unchanged template.
    """
    text = (REPOSITORY / "docs-overrides/toc.html").read_text()
    if mutation == "visible":
        text = text.replace("<!--\n", "", 1).replace("-->\n", "", 1)
    elif mutation == "conflicting":
        text = text.replace("AGPL-3.0-or-later", "MIT", 1)
    (source_repository / "toc.html").write_text(text)
    result = subprocess.run(
        [
            sys.executable,
            str(REPOSITORY / "tools/check_source_provenance.py"),
            "--root",
            str(source_repository),
            "--json",
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=CHILD_SECONDS,
    )
    report = json.loads(result.stdout)
    assert report["gate"] == "source_provenance"
    assert result.returncode == (0 if mutation is None else 2), report
    if mutation is not None:
        assert report["reasons"][0]["code"] == "source.notice"
        assert report["reasons"][0]["path"] == "toc.html"


def _with_end_years(name: str, concepts: int, code: int) -> str:
    """Return an actual file whose notice and copyright records carry the named end years."""
    text = (REPOSITORY / name).read_text()
    for start, year in (("1996", concepts), ("2020", code)):
        text, count = re.subn(rf"\b{start}([–-])20\d\d\b", rf"{start}\g<1>{year}", text)
        assert count
    return text


@pytest.mark.parametrize("name", NOTICES)
@pytest.mark.parametrize(
    ("now", "year", "accepted"),
    [
        (LAST_OF_2026, 2026, True),
        (LAST_OF_2026, 2027, False),
        (FIRST_OF_2027, 2025, False),
        (FIRST_OF_2027, 2026, True),
        (FIRST_OF_2027, 2027, True),
        (FIRST_OF_2027, 2028, False),
    ],
)
def test_end_year_runs_from_2026_to_the_current_utc_year(
    name: str, now: datetime, year: int, accepted: bool
) -> None:
    """Accept an unchanged 2026 notice and one of the running year on both sides of a new year."""
    text = _with_end_years(name, year, year)
    markdown, sidecar = name.endswith(".md"), name.endswith(".license")
    assert validate_notice(text, markdown=markdown, sidecar=sidecar, now=now) is accepted


@pytest.mark.parametrize("name", NOTICES)
def test_both_parts_of_a_notice_carry_the_same_end_year(name: str) -> None:
    """Refuse a notice of which only one line was brought to the new year."""
    text = _with_end_years(name, 2027, 2026)
    markdown, sidecar = name.endswith(".md"), name.endswith(".license")
    assert not validate_notice(text, markdown=markdown, sidecar=sidecar, now=FIRST_OF_2027)


def test_copyright_records_carry_the_end_year_of_their_notice() -> None:
    """Refuse a sidecar whose records stayed behind the notice above them."""
    name = "repository-domain.json.license"
    notice = _with_end_years(name, 2027, 2027).splitlines()[:7]
    records = _with_end_years(name, 2026, 2026).splitlines()[7:]
    text = "\n".join([*notice, *records])
    assert not validate_notice(text, sidecar=True, now=FIRST_OF_2027)


def test_end_year_is_counted_in_utc(source_repository: Path) -> None:
    """Refuse the new year while it has begun in one zone only."""
    (source_repository / "README.md").write_text(_with_end_years("README.md", 2027, 2027))
    early = datetime(2027, 1, 1, 0, 30, tzinfo=timezone(timedelta(hours=1)))
    assert validate_provenance(source_repository, now=early).exit_code == 2
    assert validate_provenance(source_repository, now=early + timedelta(hours=1)).exit_code == 0


def test_the_clock_is_read_when_no_time_is_given(source_repository: Path) -> None:
    """Accept the running year without a given time and refuse the year after it."""
    year = datetime.now(UTC).year
    page = source_repository / "README.md"
    page.write_text(_with_end_years("README.md", year, year))
    assert validate_provenance(source_repository).exit_code == 0
    assert validate_notice(page.read_text(), markdown=True)
    page.write_text(_with_end_years("README.md", year + 1, year + 1))
    assert validate_provenance(source_repository).exit_code == 2


def uncited_licences(text: str) -> list[str]:
    """Return the first path of each entry whose other licence lacks its reason or its decision.

    Parameters
    ----------
    text : str
        Content of ``REUSE.toml``.

    Returns
    -------
    list[str]
        Paths of the entries that a reader cannot trace to a reason.
    """
    found = []
    pieces = text.split("[[annotations]]\n")
    for before, entry in itertools.pairwise(pieces):
        table = tomllib.loads(entry)
        if table["SPDX-License-Identifier"] == "AGPL-3.0-or-later":
            continue
        reason = before.rpartition("\n\n")[2]
        own = "Miroslav Šotek" in table["SPDX-FileCopyrightText"]
        cited = re.search(r"^# Decision record: sha256:[0-9a-f]{64}$", reason, re.M)
        if not reason.startswith("# ") or (own and not cited):
            found.append(table["path"][0])
    return found


def test_every_other_licence_gives_its_reason_and_the_decision_of_the_owner() -> None:
    """An entry of the owner cites a recorded decision, one of somebody else only says why."""
    text = (REPOSITORY / "REUSE.toml").read_text(encoding="utf-8")
    assert uncited_licences(text) == []
    without = re.sub(r"^# Decision record: .*\n", "", text, flags=re.M)
    owned = uncited_licences(without)
    assert "docs/assets/brand/**" in owned
    bare = uncited_licences(re.sub(r"^#.*\n", "", text, flags=re.M))
    assert bare == owned
