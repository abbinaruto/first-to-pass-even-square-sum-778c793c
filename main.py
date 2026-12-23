#!/usr/bin/env python3
"""Sum of squares of the even integers in /input/<id>.in -> /output/<id>.out.

Integers run to 1,000 digits, so exact Python ints are mandatory and float
is disqualifying. Parity is read off the last digit byte before converting,
so odd tokens (half the input, including the huge ones) never pay for a
big-int parse; only even tokens are converted and squared.
"""
import os


def solve(data):
    total = 0
    for token in data.split():
        if token[-1:] in b"02468":
            value = int(token)
            total += value * value
    return total


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_name, "w") as handle:
        handle.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
