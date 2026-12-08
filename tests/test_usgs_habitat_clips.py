from __future__ import annotations

import struct

import pytest

from scripts.extract_usgs_frt_habitat_clips import (
    ALLOWED_MEMBERS,
    BLOCKS,
    inspect_dbf_header,
    inspect_shapefile_header,
)


def test_habitat_clip_allowlist_contains_five_complete_blocks_and_dataset_docs():
    assert len(BLOCKS) == 5
    assert len(ALLOWED_MEMBERS) == 43
    assert "DataDictionary_HabitatTypes.pdf" in ALLOWED_MEMBERS
    assert all(f"{block}.shp" in ALLOWED_MEMBERS for block in BLOCKS)
    assert all(f"{block}.prj" in ALLOWED_MEMBERS for block in BLOCKS)


def test_shapefile_header_extracts_type_and_bounds():
    payload = bytearray(100)
    struct.pack_into(">i", payload, 0, 9994)
    struct.pack_into(">i", payload, 24, 50)
    struct.pack_into("<ii", payload, 28, 1000, 5)
    struct.pack_into("<8d", payload, 36, -81.0, 24.0, -80.0, 26.0, -5.0, 0.0, 0.0, 0.0)
    result = inspect_shapefile_header(bytes(payload))
    assert result["shape_type"] == 5
    assert result["xy_bounds"] == {
        "xmin": -81.0, "ymin": 24.0, "xmax": -80.0, "ymax": 26.0
    }
    assert result["file_length_bytes_from_header"] == 100


def test_shapefile_header_rejects_invalid_signature():
    with pytest.raises(ValueError, match="signature/version"):
        inspect_shapefile_header(b"\0" * 100)


def test_dbf_header_extracts_fields_and_record_count():
    payload = bytearray(32 + 32 + 1 + 4)
    struct.pack_into("<I", payload, 4, 1)
    struct.pack_into("<HH", payload, 8, 65, 4)
    payload[32:43] = b"Habitat\0\0\0\0"
    payload[43] = ord("C")
    payload[48] = 3
    payload[64] = 0x0D
    result = inspect_dbf_header(bytes(payload))
    assert result["record_count"] == 1
    assert result["fields"] == [{"name": "Habitat", "type": "C", "length": 3, "decimals": 0}]


def test_dbf_header_rejects_missing_terminator():
    payload = bytearray(64)
    struct.pack_into("<HH", payload, 8, 64, 0)
    payload[64] = 0
    with pytest.raises(ValueError, match="terminator"):
        inspect_dbf_header(bytes(payload))
