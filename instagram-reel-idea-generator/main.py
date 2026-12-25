import argparse
import sys

from reel_generator.formatter import display_ideas
from reel_generator.generator import generate_reel_ideas


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate 5 Instagram Reel ideas (Hook, 30s Script, Caption, 5 Hashtags) for any topic."
    )
    parser.add_argument(
        "topic",
        nargs="*",
        help="Topic for the Instagram Reels (e.g. Gym, Coding, Cooking). If omitted, prompts interactively.",
    )
    parser.add_argument(
        "--plain",
        action="store_true",
        help="Print plain text output without rich colors or boxes.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    topic = " ".join(args.topic).strip()

    if not topic:
        try:
            topic = input("Enter a Reel topic (e.g. Gym): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nCancelled.")
            return 1

    if not topic:
        print("Error: Please enter a valid non-empty topic.", file=sys.stderr)
        return 1

    ideas = generate_reel_ideas(topic)
    display_ideas(topic, ideas, plain=args.plain)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
