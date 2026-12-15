"""Command line interface for jejakdata."""

from __future__ import annotations

import argparse
import json
import sys

from .core import GUIDE, Report, check_email, check_phone, check_username

ICONS = {"ok": "OK ", "warn": "WARN", "bad": "BAD ", "info": "INFO"}


def render(report: Report, lang: str) -> str:
    lines = [f"jejakdata {report.kind}: {report.target}",
             f"Score: {report.score}/100", ""]
    for finding in report.findings:
        lines.append(f"[{ICONS[finding.level]}] {finding.message}")
    if report.advice:
        lines += ["", report.advice]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="jejakdata",
        description="Check your own email, phone, and username footprint lawfully.")
    parser.add_argument("--lang", choices=["en", "id"], default="en")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, help_text in [("email", "check your own email address"),
                            ("hp", "check your own Indonesian mobile number"),
                            ("username", "check your username on public platforms")]:
        p = sub.add_parser(name, help=help_text)
        p.add_argument("value")
        p.add_argument("--lang", choices=["en", "id"], default=None)
        p.add_argument("--json", action="store_true")
    p = sub.add_parser("panduan", help="lawful steps if your data was misused")
    p.add_argument("--lang", choices=["en", "id"], default=None)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    lang = getattr(args, "lang", None) or "en"

    if args.command == "panduan":
        if args.json:
            print(json.dumps({"guide": GUIDE[lang]}, ensure_ascii=False))
        else:
            print(GUIDE[lang])
        return 0

    if args.command == "email":
        report = check_email(args.value, lang=lang)
    elif args.command == "hp":
        report = check_phone(args.value, lang=lang)
    else:
        report = check_username(args.value, lang=lang)
    if args.json:
        print(json.dumps(report.to_dict(), ensure_ascii=False))
    else:
        print(render(report, lang))
    return 0 if report.score >= 50 else 1


if __name__ == "__main__":
    sys.exit(main())
