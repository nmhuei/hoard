#!/usr/bin/env python3
"""Regenerate nonce-bound RCE payloads and optionally run the live battery."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "nonce-bound-output"


def default_nonce() -> str:
    return "CDX04_VERIFY_" + time.strftime("%Y%m%d_%H%M%S") + f"_{os.getpid()}"


def run_step(cmd: list[str], out_dir: Path, label: str, dry_run: bool) -> dict:
    rec = {"label": label, "cmd": cmd, "returncode": None, "stdout_file": f"{label}.stdout.txt", "stderr_file": f"{label}.stderr.txt"}
    if dry_run:
        rec["returncode"] = 0
        return rec
    proc = subprocess.run(cmd, cwd=str(ROOT), text=True, capture_output=True)
    rec["returncode"] = proc.returncode
    (out_dir / rec["stdout_file"]).write_text(proc.stdout, encoding="utf-8", errors="replace")
    (out_dir / rec["stderr_file"]).write_text(proc.stderr, encoding="utf-8", errors="replace")
    return rec


def latest_manifest() -> str:
    paths = sorted((HERE / "selected-rce-variant-payloads").glob("*/manifest.json"))
    if not paths:
        raise SystemExit("no selected RCE manifest was generated")
    return str(paths[-1].relative_to(HERE))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="", help="fresh instance base URL; omit to only regenerate payloads")
    parser.add_argument("--nonce", default=default_nonce())
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--continue-after-error", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    steps = [
        [
            sys.executable,
            str(HERE / "rce_gadget_variant_lab.py"),
            "--nonce",
            args.nonce,
        ],
        [
            sys.executable,
            str(HERE / "minimal_pickle_gadget_builder.py"),
            "--nonce",
            args.nonce,
        ],
        [
            sys.executable,
            str(HERE / "rce_variant_manifest_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_unicode_boundary_manifest_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ascii_delimiter_manifest_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ascii_priority_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_control_byte_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_multipart_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_json_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_yaml_ini_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_xml_html_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_headers_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_csv_table_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_python_literal_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_length_prefixed_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_binary_serial_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_codec_stack_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_archive_container_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_sqlite_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_plist_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_line_config_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_marshal_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_dbm_shelve_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_asn1_der_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_armor_token_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_protobuf_wire_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_cookie_morsel_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_shlex_argv_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_netrc_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_markdown_frontmatter_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_text_transfer_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_sexpr_edn_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_mbox_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_syslog_logfmt_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_dns_zone_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ical_vcard_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_warc_http_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ldif_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_subtitle_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_graphviz_dot_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_patch_diff_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_feed_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_gettext_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ipynb_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_pgn_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_png_text_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_jpeg_metadata_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_pdf_metadata_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_media_metadata_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ebml_metadata_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ttf_name_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_elf_note_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_wasm_custom_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_java_class_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_pcapng_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_pcap_classic_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_iso9660_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_rpm_header_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_pe_coff_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_macho_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ole_cfb_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_ar_deb_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_registry_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_cabinet_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_wad_pak_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_bmp_ico_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_git_object_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_xar_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_dicom_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_urlencoded_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "inner_urlsafe_b64_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "outer_hex_differential_manifest_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "text_outer_normalization_manifest_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "digest_truncation_manifest_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "priority_live_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "parser_bug_model_coverage.py"),
        ],
        [
            sys.executable,
            str(HERE / "coverage_guided_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "live_superqueue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "live_hit_escalator.py"),
            "--top",
            "20",
        ],
        [
            sys.executable,
            str(HERE / "first_strike_queue_builder.py"),
        ],
        [
            sys.executable,
            str(HERE / "state_compatible_queue_builder.py"),
        ],
    ]
    if os.environ.get("CODEX04_ALLOW_LOCAL_PICKLE_SELFTEST") == "1":
        steps.extend(
            [
                [
                    sys.executable,
                    str(HERE / "local_response_surface_matrix.py"),
                    "--max-executions",
                    "140",
                    "--limit-per-manifest",
                    "48",
                    "--marker",
                    args.nonce,
                ],
                [
                    sys.executable,
                    str(HERE / "surface_safe_queue_builder.py"),
                    "--limit",
                    "48",
                    "--max-truncation",
                    "256",
                ],
                [
                    sys.executable,
                    str(HERE / "response_native_queue_builder.py"),
                    "--limit",
                    "48",
                    "--max-truncation",
                    "512",
                ],
            ]
        )
    steps.append(
        [
            sys.executable,
            str(HERE / "rce_payload_semantics_audit.py"),
        ]
    )
    if args.base:
        live_cmd = [
            sys.executable,
            str(HERE / "live_full_battery_runner.py"),
            "--base",
            args.base,
            "--timeout",
            str(args.timeout),
            "--marker",
            args.nonce,
        ]
        if args.continue_after_error:
            live_cmd.append("--continue-after-error")
        steps.append(live_cmd)

    results = []
    for idx, cmd in enumerate(steps, 1):
        rec = run_step(cmd, out_dir, f"step{idx:02d}", args.dry_run)
        results.append(rec)
        if rec["returncode"] != 0:
            break

    manifest = None
    if not args.dry_run and results and results[-1]["returncode"] == 0:
        try:
            manifest = latest_manifest()
        except SystemExit:
            manifest = None

    summary = {
        "nonce": args.nonce,
        "base": args.base,
        "dry_run": args.dry_run,
        "manifest": manifest,
        "steps": results,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# nonce_bound_live_runner",
        "",
        f"nonce: `{args.nonce}`",
        f"base: `{args.base}`",
        f"manifest: `{manifest}`",
        "",
    ]
    for rec in results:
        lines.append(f"- `{rec['label']}` rc={rec['returncode']} cmd=`{' '.join(rec['cmd'])}`")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if results and results[-1]["returncode"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
