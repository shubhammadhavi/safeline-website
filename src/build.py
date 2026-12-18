"""Command line entry point. Select a mode before loading rendering modules."""

import argparse
import os

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["preview", "deploy"], default="preview", nargs="?")
    os.environ["SAFELINE_MODE"] = parser.parse_args().mode
    from builder import build

    build()
