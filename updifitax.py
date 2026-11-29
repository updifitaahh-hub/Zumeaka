#!/usr/bin/env python3
import sys

if len(sys.argv) < 2:
    print("Isticmaalka: updifitax <magaca_faylka.som>")
    sys.exit(1)

faylka = sys.argv[1]

try:
    with open(faylka, 'r', encoding='utf-8') as f:
        code = f.read()

    erayo = {
        "haddii_kale ": "elif ",
        "haddii ": "if ",
        "kale:": "else:",
        "intay ": "while ",
        "run": "True",
        "been": "False"
    }

    for som, eng in erayo.items():
        code = code.replace(som, eng)

    deegaan = {
        "qor": print,
        "weydii": input,
        "tiro": int,
        "qoraal": str
    }

    exec(code, deegaan)

except FileNotFoundError:
    print(f"Cilad: Faylka '{faylka}' lama helin!")
except Exception as e:
    print(f"Cilad ayaa ka dhacday code-kaaga: {e}")

