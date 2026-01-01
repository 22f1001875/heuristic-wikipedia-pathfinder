import argparse
from bfs_traversal import find_path


def main():
    parser = argparse.ArgumentParser(
        description="Heuristic-guided Wikipedia navigation solver"
    )

    parser.add_argument(
        "--start",
        required=True,
        help="Starting Wikipedia page title"
    )

    parser.add_argument(
        "--target",
        required=True,
        help="Target Wikipedia page title"
    )

    parser.add_argument(
        "--depth",
        type=int,
        default=2,
        help="Maximum search depth (default: 2)"
    )

    args = parser.parse_args()

    print(f"Searching path from '{args.start}' to '{args.target}' (depth={args.depth})")
    print("-" * 60)

    path = find_path(
        start=args.start,
        target=args.target,
        max_depth=args.depth
    )

    if path:
        print("✅ Path found:")
        for step in path:
            print(f" → {step}")
    else:
        print("❌ No path found within given depth.")


if __name__ == "__main__":
    main()
