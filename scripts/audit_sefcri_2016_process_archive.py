#!/usr/bin/env python3
"""Inventory and selectively extract the official 2016 SEFCRI fish archive.

Research-only. The NCEI journal describes a RAW_Data/SEFCRI directory inside
accession 0169400 version 2.2, although those raw SEFCRI tables are not separately
listed as child records in the InPort hierarchy. This script inventories the
published archive and extracts only SEFCRI raw files and fish data dictionaries.
It does not modify the analysis-ready dataset or production LUPITA data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tarfile
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ARCHIVE_URL = "https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/download/169400.2.2.tar.gz"
MAX_ARCHIVE_BYTES = 200 * 1024 * 1024
MAX_EXTRACTED_BYTES = 200 * 1024 * 1024
MAX_RELEVANT_FILES = 500


def extract_html_link_diagnostics(body: bytes, response_url: str) -> dict:
    """Extract bounded page title and anchor links without following them."""
    text = body.decode("utf-8", errors="replace")

    class PageParser(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.title_parts = []
            self.links = []
            self._in_title = False
            self._anchor = None

        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)
            if tag.casefold() == "title":
                self._in_title = True
            elif tag.casefold() == "a" and attrs.get("href") and len(self.links) < 50:
                href = attrs["href"].strip()
                if href:
                    self._anchor = {"href": href[:2048], "text_parts": []}

        def handle_data(self, data):
            if self._in_title:
                self.title_parts.append(data)
            if self._anchor is not None:
                self._anchor["text_parts"].append(data)

        def handle_endtag(self, tag):
            if tag.casefold() == "title":
                self._in_title = False
            elif tag.casefold() == "a" and self._anchor is not None:
                label = " ".join(" ".join(self._anchor.pop("text_parts")).split())[:160]
                href = self._anchor["href"]
                resolved = urljoin(response_url, href)
                parsed = urlparse(resolved)
                link = {"href": href, "text": label}
                if parsed.scheme in {"http", "https"} and parsed.netloc:
                    link["resolved_url"] = resolved[:2048]
                self.links.append(link)
                self._anchor = None

    parser = PageParser()
    parser.feed(text)
    title = " ".join(" ".join(parser.title_parts).split())[:200]
    return {"page_title": title or None, "html_links": parser.links}


class ArchiveResponseError(ValueError):
    """A successful HTTP response that did not contain the expected archive."""

    def __init__(self, message: str, diagnostics: dict):
        super().__init__(message)
        self.diagnostics = diagnostics


def build_session() -> requests.Session:
    retry = Retry(
        total=5, connect=5, read=3, status=4, backoff_factor=2,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET"}),
        respect_retry_after_header=True, raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry, pool_connections=2, pool_maxsize=2)
    session = requests.Session()
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update({
        "User-Agent": "LUPITA-research-audit/1.0 (NOAA NCEI accession 0169400 source inventory)"
    })
    return session


def download_archive(url: str, destination: Path, session=None,
                     max_bytes: int = MAX_ARCHIVE_BYTES, timeout=(30, 300)) -> dict:
    client = session or build_session()
    response = client.get(url, stream=True, timeout=timeout)
    response.raise_for_status()
    declared = response.headers.get("Content-Length")
    if declared and int(declared) > max_bytes:
        raise ValueError(f"Archive Content-Length {declared} exceeds {max_bytes} byte limit")
    digest = hashlib.sha256()
    total = 0
    partial = destination.with_name(destination.name + ".part")
    try:
        with partial.open("wb") as handle:
            for chunk in response.iter_content(1024 * 1024):
                if not chunk:
                    continue
                total += len(chunk)
                if total > max_bytes:
                    raise ValueError(f"Archive exceeded {max_bytes} byte download limit")
                handle.write(chunk)
                digest.update(chunk)
        if total == 0:
            raise RuntimeError("NCEI archive download was empty")
        os.replace(partial, destination)
    except Exception:
        partial.unlink(missing_ok=True)
        raise
    finally:
        response.close()
    if not tarfile.is_tarfile(destination):
        response_body = destination.read_bytes()[:65536]
        preview = response_body[:1024].decode("utf-8", errors="replace")
        content_type = response.headers.get("Content-Type", "")
        diagnostics = {
            "http_status": response.status_code,
            "response_url": response.url,
            "content_type": content_type,
            "declared_content_length": int(declared) if declared and declared.isdigit() else None,
            "downloaded_bytes": total,
            "body_preview": " ".join(preview.split())[:500],
        }
        if "html" in content_type.casefold() or response_body.lstrip().lower().startswith((b"<!doctype html", b"<html")):
            diagnostics.update(extract_html_link_diagnostics(response_body, response.url))
        destination.unlink(missing_ok=True)
        raise ArchiveResponseError(
            "Downloaded NCEI response is not a readable tar archive "
            f"(HTTP {response.status_code}; content-type={diagnostics['content_type']!r})",
            diagnostics,
        )
    return {
        "url": url, "bytes": total, "sha256": digest.hexdigest(),
        "content_type": response.headers.get("Content-Type", ""),
        "declared_content_length": int(declared) if declared and declared.isdigit() else None,
    }


def classify_member(member_name: str) -> str | None:
    """Return extraction class for relevant source members; otherwise None."""
    path = PurePosixPath(member_name.replace("\\", "/"))
    parts = [part.casefold() for part in path.parts]
    if path.is_absolute() or ".." in parts:
        return None
    for index in range(len(parts) - 1):
        if parts[index] == "raw_data" and parts[index + 1] == "sefcri":
            return "sefcri_raw_data"
    if "data_documentation" in parts:
        return "data_documentation"
    if "data" in parts and "0-data" in parts:
        basename = path.name.casefold()
        if "sefcri" in basename or "fish" in basename or "boatlog" in basename:
            return "original_sefcri_or_fish_source"
    basename = path.name.casefold()
    if basename.startswith("rawdatadictionary_fish") or basename in {
        "ar_datadictionary.csv", "codedictionary_sept2018_species.csv",
        "codedictionary_sept2018_strat.csv",
    }:
        return "fish_data_dictionary"
    return None


def safe_relative_path(member_name: str) -> Path:
    normalized = member_name.replace("\\", "/")
    path = PurePosixPath(normalized)
    if path.is_absolute() or not path.parts or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError(f"Unsafe archive member path: {member_name!r}")
    return Path(*path.parts)


def inventory_and_extract(archive_path: Path, output_dir: Path,
                          max_extracted_bytes: int = MAX_EXTRACTED_BYTES,
                          max_files: int = MAX_RELEVANT_FILES) -> dict:
    extracted_root = output_dir / "extracted"
    extracted_root.mkdir(parents=True, exist_ok=True)
    inventory, extracted, skipped_unsafe = [], [], []
    total_extract_bytes = 0
    with tarfile.open(archive_path, mode="r:gz") as archive:
        members = archive.getmembers()
        if len(members) > 20000:
            raise ValueError(f"Archive contains too many members: {len(members)}")
        for member in members:
            category = classify_member(member.name)
            entry = {
                "path": member.name, "size_bytes": member.size,
                "member_type": "file" if member.isfile() else "directory" if member.isdir() else "other",
                "relevant_category": category, "extracted": False,
            }
            inventory.append(entry)
            if category is None:
                continue
            if member.issym() or member.islnk():
                skipped_unsafe.append(member.name)
                continue
            if not member.isfile():
                continue
            if len(extracted) >= max_files:
                raise ValueError(f"Relevant archive files exceed {max_files} file limit")
            if member.size < 0 or total_extract_bytes + member.size > max_extracted_bytes:
                raise ValueError(f"Relevant archive content exceeds {max_extracted_bytes} byte extraction limit")
            relative = safe_relative_path(member.name)
            destination = extracted_root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            source = archive.extractfile(member)
            if source is None:
                raise RuntimeError(f"Could not read archive member: {member.name}")
            digest, written = hashlib.sha256(), 0
            with source, destination.open("wb") as target:
                while True:
                    chunk = source.read(1024 * 1024)
                    if not chunk:
                        break
                    written += len(chunk)
                    if written > member.size or total_extract_bytes + written > max_extracted_bytes:
                        destination.unlink(missing_ok=True)
                        raise ValueError(f"Archive member exceeded declared/total size: {member.name}")
                    target.write(chunk)
                    digest.update(chunk)
            if written != member.size:
                destination.unlink(missing_ok=True)
                raise ValueError(f"Archive member size mismatch for {member.name}: {written} != {member.size}")
            total_extract_bytes += written
            entry["extracted"] = True
            extracted.append({
                "archive_path": member.name, "relative_path": str(relative),
                "category": category, "bytes": written, "sha256": digest.hexdigest(),
            })
    return {
        "archive_member_count": len(inventory),
        "relevant_member_count": sum(1 for item in inventory if item["relevant_category"]),
        "extracted_file_count": len(extracted), "extracted_bytes": total_extract_bytes,
        "unsafe_members_skipped": skipped_unsafe,
        "members": inventory, "extracted_files": extracted,
    }


def run(output_dir: Path, url: str = ARCHIVE_URL) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    archive_path = output_dir / "169400.2.2.tar.gz"
    try:
        download_info = download_archive(url, archive_path)
    except Exception as exc:
        response = getattr(exc, "response", None)
        failure = {
            "audit": "NOAA NCEI accession 0169400 version 2.2 SEFCRI raw archive inventory",
            "status": "download_failed",
            "failed_at_utc": datetime.now(timezone.utc).isoformat(),
            "source_url": url,
            "failure": {
                "exception_type": type(exc).__name__,
                "message": str(exc),
                "http_status": getattr(response, "status_code", None),
                "response_url": getattr(response, "url", None),
            },
            "response_diagnostics": getattr(exc, "diagnostics", None),
            "request_policy": {
                "streaming": True,
                "connect_timeout_seconds": 30,
                "read_timeout_seconds": 300,
                "retry_total": 5,
                "retry_connect": 5,
                "retry_read": 3,
                "retry_status": 4,
                "backoff_factor_seconds": 2,
                "retryable_status_codes": [429, 500, 502, 503, 504],
            },
            "archive_downloaded": False,
            "scientific_results_available": False,
            "guardrails": {
                "research_only": True, "analysis_ready_data_modified": False,
                "production_eligible": False, "data_branch_export": False,
                "identifier_normalization": False,
            },
        }
        (output_dir / "raw_archive_acquisition_failure.json").write_text(
            json.dumps(failure, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        raise
    try:
        extraction = inventory_and_extract(archive_path, output_dir)
    finally:
        archive_path.unlink(missing_ok=True)
    manifest = {
        "audit": "NOAA NCEI accession 0169400 version 2.2 SEFCRI raw archive inventory",
        "status": "completed", "acquired_at_utc": datetime.now(timezone.utc).isoformat(),
        "archive": {**download_info, "published_version": "2.2", "archive_retained_in_artifact": False},
        "extraction": extraction,
        "guardrails": {
            "research_only": True, "analysis_ready_data_modified": False,
            "production_eligible": False, "data_branch_export": False,
            "identifier_normalization": False,
            "only_relevant_raw_and_dictionary_files_extracted": True,
        },
    }
    (output_dir / "raw_archive_inventory.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--url", default=ARCHIVE_URL)
    args = parser.parse_args()
    result = run(args.output_dir, args.url)
    print(json.dumps({
        "status": result["status"], "archive_sha256": result["archive"]["sha256"],
        "archive_bytes": result["archive"]["bytes"],
        "archive_member_count": result["extraction"]["archive_member_count"],
        "relevant_member_count": result["extraction"]["relevant_member_count"],
        "extracted_file_count": result["extraction"]["extracted_file_count"],
        "extracted_bytes": result["extraction"]["extracted_bytes"],
    }, indent=2))


if __name__ == "__main__":
    main()
