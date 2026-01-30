import argparse
import sys
import os

from wikiTree.io.tree_maker import parse_xml

def main() -> None:
    parser = argparse.ArgumentParser(
        prog="wikiTree CLI",
        description="Process Wikipedia XML dump and create a revision tree."
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # --------------------------------------------------
    # Create tree
    # --------------------------------------------------
    new_parser = subparsers.add_parser(
        "xml2tree", help="parse XML and create a revision tree")
    new_parser.add_argument("--xml_file",
                            required=True,
                            help="Input XML filename")
    # --------------------------------------------------

    args = parser.parse_args()

    # --------------------------------------------------
    # Dispatch
    # --------------------------------------------------
    if args.command == "xml2tree":
        if not os.path.exists(args.xml_file):
            print(f"Error: {args.xml_file} does not exist.")
            sys.exit(1)

        parse_xml(args.xml_file)
        print(f"Wikipedia revision tree created from {args.xml_file}.")

    else:
        parser.print_help()
        sys.exit(1)
    # --------------------------------------------------