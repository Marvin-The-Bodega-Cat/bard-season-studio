from __future__ import annotations

import argparse

from .engine import build_media_package
from .io import load_season, write_json


def main(argv=None):
    parser = argparse.ArgumentParser(description="Turn season data into Bard media packages.")
    parser.add_argument("--season", required=True, help="Season JSON input.")
    parser.add_argument("--output", required=True, help="Media package JSON output.")
    parser.add_argument("--dry-run-voice", action="store_true", help="Generate ElevenLabs payloads without calling the API.")
    args = parser.parse_args(argv)

    season = load_season(args.season)
    package = build_media_package(season, dry_run_voice=args.dry_run_voice)
    write_json(args.output, package)

    print(f"season: {package.season_id} / {package.title}")
    print(f"episodes: {len(package.episodes)}")
    print(f"shorts: {len(package.shorts)}")
    print(f"scenes: {len(package.scenes)}")
    print(f"voice_provider: {package.voice['provider']} dry_run={package.voice['dry_run']}")
    print(f"renderer: {package.assembly['renderer']}")
    print(f"output: {args.output}")


if __name__ == "__main__":
    main()
