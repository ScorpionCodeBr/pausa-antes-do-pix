"""CLI: pausa-pix check "message" [--lang pt|en|es] — fully local."""

import argparse
import json
import sys

from .risk import VERSION, check_message


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pausa-pix")
    parser.add_argument("--version", action="version", version=f"pausa-pix {VERSION}")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_check = sub.add_parser("check", help="score a suspicious message (locally)")
    p_check.add_argument("message")
    p_check.add_argument("--lang", default="pt", choices=["pt", "en", "es"])
    args = parser.parse_args(argv)
    if args.cmd == "check":
        result = check_message(args.message, lang=args.lang)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
