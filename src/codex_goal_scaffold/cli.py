from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .doctor import analyze_repository, format_human_report, format_json_report
from .scaffold import ScaffoldOptions, UnsafeOverwriteError, scaffold_project
from .templates import SUPPORTED_LICENSES, SUPPORTED_PROJECT_TYPES, list_template_names


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="codex-goal-scaffold",
        description="Scaffold maintainable OSS repositories for Codex-driven development.",
    )
    parser.add_argument("--version", action="store_true", help="show version and exit")
    subparsers = parser.add_subparsers(dest="command")

    init = subparsers.add_parser("init", help="create a new OSS project scaffold")
    init.add_argument("project_name", help="plain directory name to create")
    init.add_argument("--type", choices=SUPPORTED_PROJECT_TYPES, default="python-cli")
    init.add_argument("--license", choices=SUPPORTED_LICENSES, default="MIT")
    init.add_argument("--dry-run", action="store_true", help="print files without writing")
    init.add_argument("--force", action="store_true", help="overwrite generated files if they already exist")
    init.add_argument("--description", default=None, help="optional project description")
    init.add_argument("--author", default=None, help="optional author name for license metadata")

    doctor = subparsers.add_parser("doctor", help="check OSS maintainer files in the current repository")
    doctor.add_argument("--json", action="store_true", help="print machine-readable JSON")

    subparsers.add_parser("templates", help="list built-in templates")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.version:
        from . import __version__

        print(__version__)
        return 0

    if args.command == "init":
        options = ScaffoldOptions(
            project_name=args.project_name,
            project_type=args.type,
            license_id=args.license,
            description=args.description,
            author=args.author,
        )
        target_root = Path.cwd() / args.project_name
        try:
            result = scaffold_project(
                target_root,
                options,
                dry_run=args.dry_run,
                force=args.force,
            )
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        except UnsafeOverwriteError as exc:
            print("error: refusing to overwrite existing files without --force", file=sys.stderr)
            for conflict in exc.conflicts:
                print(f"  {conflict}", file=sys.stderr)
            return 1

        if result.dry_run:
            print(f"Would create {len(result.files)} files in {result.root}:")
        else:
            print(f"Created {len(result.files)} files in {result.root}:")
        for relative_path in result.files:
            print(f"  {relative_path}")
        return 0

    if args.command == "doctor":
        root = Path.cwd()
        checks = analyze_repository(root)
        if args.json:
            print(format_json_report(root, checks))
        else:
            print(format_human_report(root, checks))
        return 0

    if args.command == "templates":
        print("Built-in templates:")
        for template_name in list_template_names():
            print(f"  {template_name}")
        return 0

    parser.print_help()
    return 0
