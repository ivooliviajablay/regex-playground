#!/usr/bin/env python3
"""
Regex Playground — Interactive regex testing environment with live matching, capture group visualiz
"""
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Regex Playground")
    parser.add_argument("--input", "-i", help="Input file")
    parser.add_argument("--output", "-o", help="Output file")
    args = parser.parse_args()
    
    print("✅ Regex Playground — Ready to process!")
    if args.input:
        print(f"   Input: {args.input}")
    if args.output:
        print(f"   Output: {args.output}")

if __name__ == "__main__":
    main()
