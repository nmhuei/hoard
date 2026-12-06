#!/usr/bin/env python3
"""Run the prepared cucumber-farm live probe battery against one fresh instance."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def latest(pattern: str) -> Path:
    paths = sorted(HERE.glob(pattern))
    if not paths:
        raise SystemExit(f"missing required artifact matching {pattern}")
    return paths[-1]


def optional_latest(pattern: str) -> Path | None:
    paths = sorted(HERE.glob(pattern))
    return paths[-1] if paths else None


def latest_nonce_marker() -> str | None:
    try:
        summary = latest("rce-gadget-output/*/summary.json")
    except SystemExit:
        return None
    try:
        data = json.loads(summary.read_text(encoding="utf-8"))
    except Exception:
        return None
    nonce = data.get("nonce")
    return nonce if isinstance(nonce, str) and nonce else None


def current_ranked_manifest(pattern: str, first_strike_manifest: Path, state_compatible_manifest: Path) -> Path | None:
    path = optional_latest(pattern)
    if not path:
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None
    current_sources = {
        str(first_strike_manifest.relative_to(HERE)),
        str(state_compatible_manifest.relative_to(HERE)),
    }
    selected = data.get("selected")
    if not isinstance(selected, list) or not selected:
        return None
    sources = {str(rec.get("source_manifest", "")) for rec in selected}
    if sources and sources.issubset(current_sources):
        return path
    return None


def build_plan(base: str, http_timeout: float, markers: list[str]) -> list[list[str]]:
    rce_manifest = latest("selected-rce-variant-payloads/*/manifest.json")
    first_strike_manifest = latest("first-strike-payloads/*/manifest.json")
    state_compatible_manifest = latest("state-compatible-payloads/*/manifest.json")
    response_native_manifest = current_ranked_manifest("response-native-payloads/*/manifest.json", first_strike_manifest, state_compatible_manifest)
    surface_safe_manifest = current_ranked_manifest("surface-safe-payloads/*/manifest.json", first_strike_manifest, state_compatible_manifest)
    superqueue_manifest = latest("live-superqueue-payloads/*/manifest.json")
    hit_escalation_manifest = latest("hit-escalation-payloads/*/manifest.json")
    coverage_guided_manifest = latest("coverage-guided-queue-payloads/*/manifest.json")
    priority_manifest = latest("priority-live-queue-payloads/*/manifest.json")
    inner_unicode_manifest = latest("inner-unicode-boundary-payloads/*/manifest.json")
    inner_ascii_manifest = latest("inner-ascii-priority-payloads/*/manifest.json")
    inner_control_manifest = latest("inner-control-byte-payloads/*/manifest.json")
    inner_multipart_manifest = latest("inner-multipart-payloads/*/manifest.json")
    inner_json_manifest = latest("inner-json-payloads/*/manifest.json")
    inner_yaml_ini_manifest = latest("inner-yaml-ini-payloads/*/manifest.json")
    inner_xml_html_manifest = latest("inner-xml-html-payloads/*/manifest.json")
    inner_headers_manifest = latest("inner-header-payloads/*/manifest.json")
    inner_csv_table_manifest = latest("inner-csv-table-payloads/*/manifest.json")
    inner_python_literal_manifest = latest("inner-python-literal-payloads/*/manifest.json")
    inner_length_prefixed_manifest = latest("inner-length-prefixed-payloads/*/manifest.json")
    inner_binary_serial_manifest = latest("inner-binary-serial-payloads/*/manifest.json")
    inner_codec_stack_manifest = latest("inner-codec-stack-payloads/*/manifest.json")
    inner_archive_container_manifest = latest("inner-archive-container-payloads/*/manifest.json")
    inner_sqlite_manifest = latest("inner-sqlite-payloads/*/manifest.json")
    inner_plist_manifest = latest("inner-plist-payloads/*/manifest.json")
    inner_line_config_manifest = latest("inner-line-config-payloads/*/manifest.json")
    inner_marshal_manifest = latest("inner-marshal-payloads/*/manifest.json")
    inner_dbm_shelve_manifest = latest("inner-dbm-shelve-payloads/*/manifest.json")
    inner_asn1_der_manifest = latest("inner-asn1-der-payloads/*/manifest.json")
    inner_armor_token_manifest = latest("inner-armor-token-payloads/*/manifest.json")
    inner_protobuf_wire_manifest = latest("inner-protobuf-wire-payloads/*/manifest.json")
    inner_cookie_morsel_manifest = latest("inner-cookie-morsel-payloads/*/manifest.json")
    inner_shlex_argv_manifest = latest("inner-shlex-argv-payloads/*/manifest.json")
    inner_netrc_manifest = latest("inner-netrc-payloads/*/manifest.json")
    inner_markdown_frontmatter_manifest = latest("inner-markdown-frontmatter-payloads/*/manifest.json")
    inner_text_transfer_manifest = latest("inner-text-transfer-payloads/*/manifest.json")
    inner_sexpr_edn_manifest = latest("inner-sexpr-edn-payloads/*/manifest.json")
    inner_mbox_manifest = latest("inner-mbox-payloads/*/manifest.json")
    inner_syslog_logfmt_manifest = latest("inner-syslog-logfmt-payloads/*/manifest.json")
    inner_dns_zone_manifest = latest("inner-dns-zone-payloads/*/manifest.json")
    inner_ical_vcard_manifest = latest("inner-ical-vcard-payloads/*/manifest.json")
    inner_warc_http_manifest = latest("inner-warc-http-payloads/*/manifest.json")
    inner_ldif_manifest = latest("inner-ldif-payloads/*/manifest.json")
    inner_subtitle_manifest = latest("inner-subtitle-payloads/*/manifest.json")
    inner_graphviz_dot_manifest = latest("inner-graphviz-dot-payloads/*/manifest.json")
    inner_patch_diff_manifest = latest("inner-patch-diff-payloads/*/manifest.json")
    inner_feed_manifest = latest("inner-feed-payloads/*/manifest.json")
    inner_gettext_manifest = latest("inner-gettext-payloads/*/manifest.json")
    inner_ipynb_manifest = latest("inner-ipynb-payloads/*/manifest.json")
    inner_pgn_manifest = latest("inner-pgn-payloads/*/manifest.json")
    inner_png_text_manifest = latest("inner-png-text-payloads/*/manifest.json")
    inner_jpeg_metadata_manifest = latest("inner-jpeg-metadata-payloads/*/manifest.json")
    inner_pdf_metadata_manifest = latest("inner-pdf-metadata-payloads/*/manifest.json")
    inner_media_metadata_manifest = latest("inner-media-metadata-payloads/*/manifest.json")
    inner_ebml_metadata_manifest = latest("inner-ebml-metadata-payloads/*/manifest.json")
    inner_ttf_name_manifest = latest("inner-ttf-name-payloads/*/manifest.json")
    inner_elf_note_manifest = latest("inner-elf-note-payloads/*/manifest.json")
    inner_wasm_custom_manifest = latest("inner-wasm-custom-payloads/*/manifest.json")
    inner_java_class_manifest = latest("inner-java-class-payloads/*/manifest.json")
    inner_pcapng_manifest = latest("inner-pcapng-payloads/*/manifest.json")
    inner_pcap_classic_manifest = latest("inner-pcap-classic-payloads/*/manifest.json")
    inner_iso9660_manifest = latest("inner-iso9660-payloads/*/manifest.json")
    inner_rpm_header_manifest = latest("inner-rpm-header-payloads/*/manifest.json")
    inner_pe_coff_manifest = latest("inner-pe-coff-payloads/*/manifest.json")
    inner_macho_manifest = latest("inner-macho-payloads/*/manifest.json")
    inner_ole_cfb_manifest = latest("inner-ole-cfb-payloads/*/manifest.json")
    inner_ar_deb_manifest = latest("inner-ar-deb-payloads/*/manifest.json")
    inner_registry_manifest = latest("inner-registry-payloads/*/manifest.json")
    inner_cabinet_manifest = latest("inner-cabinet-payloads/*/manifest.json")
    inner_wad_pak_manifest = latest("inner-wad-pak-payloads/*/manifest.json")
    inner_bmp_ico_manifest = latest("inner-bmp-ico-payloads/*/manifest.json")
    inner_git_object_manifest = latest("inner-git-object-payloads/*/manifest.json")
    inner_xar_manifest = latest("inner-xar-payloads/*/manifest.json")
    inner_dicom_manifest = latest("inner-dicom-payloads/*/manifest.json")
    inner_urlencoded_manifest = latest("inner-urlencoded-payloads/*/manifest.json")
    inner_urlsafe_b64_manifest = latest("inner-urlsafe-b64-payloads/*/manifest.json")
    outer_hex_manifest = latest("outer-hex-differential-payloads/*/manifest.json")
    text_outer_manifest = latest("text-outer-normalization-payloads/*/manifest.json")
    digest_manifest = latest("digest-truncation-payloads/*/manifest.json")
    marker_args = []
    for marker in markers:
        marker_args.extend(["--marker", marker])
    plan = [
        [
            sys.executable,
            str(HERE / "live_logic_bypass_oracle.py"),
            "--base",
            base,
            "--timeout",
            str(http_timeout),
        ],
    ]
    if surface_safe_manifest:
        if response_native_manifest:
            plan.append(
                [
                    sys.executable,
                    str(HERE / "live_rce_exfil_probe.py"),
                    "--base",
                    base,
                    "--manifest",
                    str(response_native_manifest.relative_to(HERE)),
                    "--limit",
                    "48",
                    "--timeout",
                    str(http_timeout),
                    *marker_args,
                ]
            )
        plan.append(
            [
                sys.executable,
                str(HERE / "live_rce_exfil_probe.py"),
                "--base",
                base,
                "--manifest",
                str(surface_safe_manifest.relative_to(HERE)),
                "--limit",
                "48",
                "--timeout",
                str(http_timeout),
                *marker_args,
            ]
        )
    plan.extend(
        [
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(first_strike_manifest.relative_to(HERE)),
            "--limit",
            "48",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(state_compatible_manifest.relative_to(HERE)),
            "--limit",
            "48",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ascii_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_control_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_multipart_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_json_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_yaml_ini_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_xml_html_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_headers_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_csv_table_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_python_literal_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_length_prefixed_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_binary_serial_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_codec_stack_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_archive_container_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_sqlite_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_plist_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_line_config_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_marshal_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_dbm_shelve_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_asn1_der_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_armor_token_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_protobuf_wire_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_cookie_morsel_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_shlex_argv_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_netrc_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_markdown_frontmatter_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_text_transfer_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_sexpr_edn_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_mbox_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_syslog_logfmt_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_dns_zone_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ical_vcard_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_warc_http_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ldif_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_subtitle_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_graphviz_dot_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_patch_diff_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_feed_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_gettext_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ipynb_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_pgn_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_png_text_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_jpeg_metadata_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_pdf_metadata_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_media_metadata_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ebml_metadata_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ttf_name_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_elf_note_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_wasm_custom_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_java_class_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_pcapng_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_pcap_classic_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_iso9660_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_rpm_header_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_pe_coff_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_macho_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ole_cfb_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_ar_deb_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_registry_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_cabinet_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_wad_pak_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_bmp_ico_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_git_object_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_xar_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_dicom_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_urlencoded_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_urlsafe_b64_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(superqueue_manifest.relative_to(HERE)),
            "--limit",
            "160",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(hit_escalation_manifest.relative_to(HERE)),
            "--limit",
            "64",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(coverage_guided_manifest.relative_to(HERE)),
            "--limit",
            "24",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(inner_unicode_manifest.relative_to(HERE)),
            "--limit",
            "180",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(priority_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(rce_manifest.relative_to(HERE)),
            "--limit",
            "128",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(outer_hex_manifest.relative_to(HERE)),
            "--limit",
            "180",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_rce_exfil_probe.py"),
            "--base",
            base,
            "--manifest",
            str(text_outer_manifest.relative_to(HERE)),
            "--limit",
            "96",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        [
            sys.executable,
            str(HERE / "live_payload_manifest_probe.py"),
            "--base",
            base,
            "--manifest",
            str(digest_manifest.relative_to(HERE)),
            "--limit",
            "234",
            "--timeout",
            str(http_timeout),
            *marker_args,
        ],
        ]
    )
    return plan


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--continue-after-error", action="store_true")
    parser.add_argument("--marker", action="append", default=[], help="extra marker/nonce to stop on")
    parser.add_argument("--no-auto-marker", action="store_true", help="do not add the latest RCE gadget nonce automatically")
    args = parser.parse_args()

    markers = list(args.marker)
    if not args.no_auto_marker:
        latest_marker = latest_nonce_marker()
        if latest_marker and latest_marker not in markers:
            markers.append(latest_marker)

    out_dir = HERE / "full-battery-output" / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    plan = build_plan(args.base, args.timeout, markers)
    (out_dir / "plan.json").write_text(json.dumps({"base": args.base, "markers": markers, "plan": plan}, indent=2), encoding="utf-8")
    lines = ["# live_full_battery_runner", "", f"base: `{args.base}`", f"markers: `{markers}`", ""]
    for idx, cmd in enumerate(plan, 1):
        lines.append(f"{idx}. `{' '.join(cmd)}`")
    (out_dir / "plan.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    if args.dry_run:
        return 0

    results = []
    for idx, cmd in enumerate(plan, 1):
        started = time.time()
        proc = subprocess.run(cmd, cwd=str(HERE.parents[1]), text=True, capture_output=True)
        rec = {
            "index": idx,
            "cmd": cmd,
            "returncode": proc.returncode,
            "seconds": time.time() - started,
            "stdout_file": f"step{idx:02d}.stdout.txt",
            "stderr_file": f"step{idx:02d}.stderr.txt",
        }
        (out_dir / rec["stdout_file"]).write_text(proc.stdout, encoding="utf-8", errors="replace")
        (out_dir / rec["stderr_file"]).write_text(proc.stderr, encoding="utf-8", errors="replace")
        results.append(rec)
        runner_name = Path(cmd[1]).name if len(cmd) > 1 else ""
        if proc.returncode == 0 and (
            runner_name == "live_rce_exfil_probe.py"
            or "NHNC{" in proc.stdout
            or "CDX04_RCE_NONCE" in proc.stdout
            or "CDX04_GADGET_NONCE" in proc.stdout
            or any(marker in proc.stdout for marker in markers)
        ):
            break
        if proc.returncode != 0 and not args.continue_after_error:
            break
    (out_dir / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps({"out_dir": str(out_dir), "results": results}, indent=2))
    return 0 if any(r["returncode"] == 0 for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
