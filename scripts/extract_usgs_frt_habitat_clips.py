#!/usr/bin/env python3
"""Extract and inspect the small USGS Florida Reef Tract HabitatClips archive.

This research-only tool reads a fixed allowlist of 43 known members through
bounded HTTP Range requests. It never accesses the multi-GB lidar/TIN archives.
"""
from __future__ import annotations

import argparse
import json
import struct
import zipfile
from pathlib import Path
from typing import Any

if __package__:
    from scripts.inventory_usgs_frt_zip_members import HttpRangeFile, RequestBudget
else:
    from inventory_usgs_frt_zip_members import HttpRangeFile, RequestBudget

ARCHIVE_URL = (
    "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/"
    "data/HabitatClips.zip"
)
BLOCKS = [f"Block{i:02d}_HabMapClip" for i in range(1, 6)]
ROOT_MEMBERS = {
    "DataDictionary_HabitatTypes.pdf",
    "Seafloor_Elevation_Change_Analysis_from_2016_to_2019_along_the_Florida_Reef_Tract_USA.txt",
    "Seafloor_Elevation_Change_Analysis_from_2016_to_2019_along_the_Florida_Reef_Tract_USA.xml",
}
BLOCK_EXTENSIONS = {".CPG", ".dbf", ".prj", ".sbn", ".sbx", ".shp", ".shp.xml", ".shx"}
ALLOWED_MEMBERS = ROOT_MEMBERS | {
    f"{block}{extension}" for block in BLOCKS for extension in BLOCK_EXTENSIONS
}
MAX_MEMBER_BYTES = 20 * 1024 * 1024
MAX_TOTAL_UNCOMPRESSED_BYTES = 64 * 1024 * 1024


def inspect_shapefile_header(payload: bytes) -> dict[str, Any]:
    if len(payload) < 100:
        raise ValueError("shapefile payload shorter than 100-byte header")
    file_code = struct.unpack(">i", payload[0:4])[0]
    file_length_words = struct.unpack(">i", payload[24:28])[0]
    version, shape_type = struct.unpack("<ii", payload[28:36])
    bounds = struct.unpack("<8d", payload[36:100])
    if file_code != 9994 or version != 1000:
        raise ValueError("invalid ESRI shapefile header signature/version")
    return {
        "file_code": file_code,
        "version": version,
        "shape_type": shape_type,
        "file_length_bytes_from_header": file_length_words * 2,
        "payload_length_bytes": len(payload),
        "header_file_length_matches_payload": file_length_words * 2 == len(payload),
        "xy_bounds": {
            "xmin": bounds[0], "ymin": bounds[1],
            "xmax": bounds[2], "ymax": bounds[3],
        },
        "z_bounds": {"min": bounds[4], "max": bounds[5]},
        "m_bounds": {"min": bounds[6], "max": bounds[7]},
    }


def inspect_dbf_header(payload: bytes) -> dict[str, Any]:
    if len(payload) < 33:
        raise ValueError("DBF payload shorter than header")
    record_count = struct.unpack("<I", payload[4:8])[0]
    header_length, record_length = struct.unpack("<HH", payload[8:12])
    if header_length > len(payload) or header_length < 33:
        raise ValueError("DBF header length outside payload")
    fields = []
    offset = 32
    while offset < header_length and payload[offset] != 0x0D:
        descriptor = payload[offset:offset + 32]
        if len(descriptor) != 32:
            raise ValueError("truncated DBF field descriptor")
        name = descriptor[:11].split(b"\0", 1)[0].decode("ascii", errors="replace")
        fields.append({
            "name": name,
            "type": chr(descriptor[11]),
            "length": descriptor[16],
            "decimals": descriptor[17],
        })
        offset += 32
    if offset >= header_length or payload[offset] != 0x0D:
        raise ValueError("DBF field terminator missing")
    expected_size = header_length + record_count * record_length
    if expected_size > len(payload):
        raise ValueError("DBF records extend beyond payload")
    return {
        "record_count": record_count,
        "header_length_bytes": header_length,
        "record_length_bytes": record_length,
        "fields": fields,
        "payload_length_bytes": len(payload),
        "records_fit_payload": expected_size <= len(payload),
    }


def inspect_archive(
    url: str = ARCHIVE_URL,
    max_total_bytes: int = 32 * 1024 * 1024,
) -> tuple[dict[str, Any], dict[str, bytes]]:
    budget = RequestBudget(max_total_bytes=max_total_bytes)
    report: dict[str, Any] = {
        "status": "failed",
        "archive_url": url,
        "purpose": "research-only extraction of exact HabitatClips members",
        "multi_gb_lidar_or_tin_archives_accessed": False,
        "allowed_member_count": len(ALLOWED_MEMBERS),
        "max_member_bytes": MAX_MEMBER_BYTES,
        "max_total_uncompressed_bytes": MAX_TOTAL_UNCOMPRESSED_BYTES,
    }
    extracted: dict[str, bytes] = {}
    try:
        remote = HttpRangeFile(url, budget)
        report["archive_size_bytes"] = remote.length
        with zipfile.ZipFile(remote, mode="r") as archive:
            infos = archive.infolist()
            names = {info.filename for info in infos}
            unexpected = sorted(names - ALLOWED_MEMBERS)
            missing = sorted(ALLOWED_MEMBERS - names)
            if unexpected or missing:
                raise ValueError(
                    f"archive member allowlist mismatch; missing={missing}, unexpected={unexpected}"
                )
            if len(infos) != len(ALLOWED_MEMBERS):
                raise ValueError("archive member count differs from exact allowlist")
            total_uncompressed = 0
            for info in infos:
                if info.is_dir() or info.file_size > MAX_MEMBER_BYTES:
                    raise ValueError(f"refusing directory or oversized member: {info.filename}")
                total_uncompressed += info.file_size
                if total_uncompressed > MAX_TOTAL_UNCOMPRESSED_BYTES:
                    raise ValueError("maximum total uncompressed extraction budget exceeded")
                payload = archive.read(info)  # zipfile verifies CRC32 before returning
                if len(payload) != info.file_size:
                    raise ValueError(f"uncompressed size mismatch: {info.filename}")
                extracted[info.filename] = payload
        block_summaries = []
        for block in BLOCKS:
            shp_name = f"{block}.shp"
            dbf_name = f"{block}.dbf"
            block_summaries.append({
                "block": block,
                "shapefile": inspect_shapefile_header(extracted[shp_name]),
                "attributes": inspect_dbf_header(extracted[dbf_name]),
                "projection_wkt": extracted[f"{block}.prj"].decode("utf-8", errors="replace"),
                "metadata_xml_member": f"{block}.shp.xml",
                "spatial_index_present": f"{block}.sbn" in extracted and f"{block}.sbx" in extracted,
            })
        report.update({
            "status": "complete",
            "member_count": len(extracted),
            "total_uncompressed_bytes": total_uncompressed,
            "members": [
                {"name": name, "size_bytes": len(payload), "crc_verified_by_zipfile": True}
                for name, payload in sorted(extracted.items())
            ],
            "blocks": block_summaries,
            "dataset_text": extracted[
                "Seafloor_Elevation_Change_Analysis_from_2016_to_2019_along_the_Florida_Reef_Tract_USA.txt"
            ].decode("utf-8", errors="replace"),
            "dataset_xml": extracted[
                "Seafloor_Elevation_Change_Analysis_from_2016_to_2019_along_the_Florida_Reef_Tract_USA.xml"
            ].decode("utf-8", errors="replace"),
            "data_dictionary_pdf_member": "DataDictionary_HabitatTypes.pdf",
        })
    except Exception as exc:
        report["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        report["range_requests"] = budget.requests
        report["range_bytes_downloaded"] = budget.total_bytes
    return report, extracted


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/usgs-frt-habitat-clips")
    parser.add_argument("--max-total-mb", type=int, default=32)
    args = parser.parse_args()
    report, extracted = inspect_archive(max_total_bytes=args.max_total_mb * 1024 * 1024)
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    for name, payload in extracted.items():
        (output / name).write_bytes(payload)
    (output / "habitat-clips-inspection.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        key: report.get(key) for key in (
            "status", "archive_size_bytes", "member_count",
            "total_uncompressed_bytes", "range_requests",
            "range_bytes_downloaded", "error",
        )
    }, indent=2))
    return 0 if report["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
