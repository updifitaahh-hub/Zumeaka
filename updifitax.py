#!/usr/bin/env python3
import sys
import time
import random

BANNER = r"""
\033[92m================================================
   __  __          ___ ____ __           
  / / / /___  ____/ (_) __// /_____ __ __
 / /_/ / __ \/ __  / / /_ / __/ __ `/ \ /
 \____/ .___/\__,_/_/_/  /_/  \__,_/_\_\ 
     /_/  Updifitax v2.0 - Af-Soomaali Lang
================================================\033[0m
"""

if len(sys.argv) < 2 or sys.argv[1] in ["--help", "-h", "caawimaad"]:
    print(BANNER)
    print("Isticmaalka: updifitax <magaca_faylka.som>\n")
    print("\033[93mErayada Aasaasiga ah:\033[0m")
    print("  qor(...)           -> Soo saar qoraal (print)")
    print("  qor_cagaar(...)    -> Qoraal midab cagaar ah")
    print("  qor_cas(...)       -> Qoraal midab casaan ah")
    print("  weydii(...)        -> Weydii su'aal (input)")
    print("  tiro(...)          -> U beddel lambar (int)")
    print("  qoraal(...)        -> U beddel qoraal (str)")
    print("  sug(ilbiriqsi)     -> Sug wakhti (time.sleep)")
    print("  nasiib(min, max)   -> Soo saar lambar bakhtiyaa-nasiib ah")
    print("\n\033[93mShuruudaha & Wareegga:\033[0m")
    print("  haddii ...:        -> If")
    print("  haddii_kale ...:   -> Elif")
    print("  kale:              -> Else")
    print("  intay ...:         -> While loop")
    print("  mid_kasta x ku_jira liis: -> For loop")
    print("  hawl magac():      -> Function (def)")
    print("  soo_celi ...       -> Return")
    sys.exit(0)

faylka = sys.argv[1]

def qor_cagaar(qoraal):
    print(f"\033[92m{qoraal}\033[0m")

def qor_cas(qoraal):
    print(f"\033[91m{qoraal}\033[0m")

try:
    with open(faylka, 'r', encoding='utf-8') as f:
        code = f.read()

    erayo = {
        "haddii_kale ": "elif ",
        "haddii ": "if ",
        "kale:": "else:",
        "intay ": "while ",
        "mid_kasta ": "for ",
        " ku_jira ": " in ",
        "hawl ": "def ",
        "soo_celi ": "return ",
        "run": "True",
        "been": "False"
    }

    for som, eng in erayo.items():
        code = code.replace(som, eng)

    deegaan = {
        "qor": print,
        "qor_cagaar": qor_cagaar,
        "qor_cas": qor_cas,
        "weydii": input,
        "tiro": int,
        "qoraal": str,
        "dherer": len,
        "sug": time.sleep,
        "nasiib": random.randint
    }

    exec(code, deegaan)

except FileNotFoundError:
    qor_cas(f"Cilad: Faylka '{faylka}' lama helin!")
except Exception as e:
    qor_cas(f"Cilad ayaa ka dhacday code-kaaga: {e}")

