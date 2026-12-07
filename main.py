"""Contest entry for "Bitcoin Closing Price on 7 December".

One exact Bitcoin price for the Binance BTC/USDT daily close on
7 December, with a single sentence of concrete reasoning behind it:
the capitulation wick, the two green closes and the short covering.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "$47,815 — after the $42,000 capitulation wick on 4 December and two straight green closes, short covering in a thin Sunday book pushes the 7 December Binance close through the $47,500 intraday high."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
