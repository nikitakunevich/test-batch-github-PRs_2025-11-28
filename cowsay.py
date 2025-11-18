#!/usr/bin/env python3
import sys

def cowsay(message):
    cow = r"""
     \   ^__^
      \  (oo)\_______
         (__)\       )\/\
             ||----w |
             ||     ||
    """
    border = " " + "_" * (len(message) + 2)
    print(border)
    print(f"< {message} >")
    print(" " + "-" * (len(message) + 2))
    print(cow)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: cowsay.py <message>")
        sys.exit(1)
    cowsay(" ".join(sys.argv[1:]))
