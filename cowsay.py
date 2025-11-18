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
    bull = r"""
     \   ^__^
      \  (BB)\_______
         (__)\       )\/\
          /  \\----w |
         (    )    ||
    """
    border = " " + "_" * (len(message) + 2)
    print(border)
    print(f"< {message} >")
    print(" " + "-" * (len(message) + 2))
    if animal == "bull":
        print(bull)
    else:
        print(cow)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="cowsay with cow or bull")
    parser.add_argument("message", nargs='+', help="Message to say")
    parser.add_argument("--animal", choices=["cow", "bull"], default="cow", help="Pick cow or bull")
    args = parser.parse_args()
    animal = args.animal
    cowsay(" ".join(args.message))
