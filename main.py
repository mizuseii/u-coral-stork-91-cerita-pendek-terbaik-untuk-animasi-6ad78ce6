#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
"u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6".

Writes the chosen short story ("Radio Rusak") to /output/entry.txt,
byte-exact, with no trailing newline. Deterministic, no network,
no randomness.
"""

import os

ENTRY = (
    "Setiap Sabtu pagi, Danu datang ke kios reparasi radio Pak Wiryo "
    "dengan radio merah yang sama. \"Rusak lagi, Pak,\" katanya, "
    "menaruh radio itu di meja penuh obeng. Pak Wiryo membukanya, "
    "meniup debu dari tabungnya, lalu menekan tombol play. Kaset di "
    "dalamnya berputar, dan suara perempuan menyanyikan lagu dangdut "
    "lama memenuhi kios. Danu duduk di lantai, memejamkan mata, "
    "tersenyum. Sudah sebelas Sabtu begitu. Sabtu kedua belas, Pak "
    "Wiryo menemukan kabel yang longgar \u2014 bukan putus, hanya "
    "terlepas rapi, seperti sengaja dicabut. Ia menatap Danu. Bocah "
    "itu menunduk. \"Di rumah, Ayah melarang kaset Ibu diputar,\" "
    "bisiknya. \"Di sini saja aku boleh dengar suaranya.\" Pak Wiryo "
    "diam, lalu menyolder kabel itu sampai permanen. Ia mengambil "
    "kaset kosong dari laci, menyalin lagunya, lalu menyelipkannya "
    "ke saku Danu. \"Sekarang suaranya ikut pulang bersamamu,\" "
    "katanya. Danu memeluk radio itu erat-erat, dan untuk pertama "
    "kalinya, ia pulang tanpa menoleh ke belakang."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
