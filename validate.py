#!/usr/bin/env python3
"""Valida cobertura pt-BR contra um diretorio EN do Chatwoot.

Uso: python validate.py --en-dir /caminho/dashboard/i18n/locale/en
Exit code 0 = 100% coberto; 1 = faltas encontradas.
"""
import argparse, json, os, sys

def flatten(d, pre=""):
    out = set()
    for k, v in d.items():
        p = f"{pre}.{k}" if pre else k
        out |= flatten(v, p) if isinstance(v, dict) else {p}
    return out

def load_dir(base):
    keys = {}
    for fn in sorted(os.listdir(base)):
        if fn.endswith(".json"):
            with open(os.path.join(base, fn), encoding="utf-8") as f:
                keys[fn] = flatten(json.load(f))
    return keys

ap = argparse.ArgumentParser()
ap.add_argument("--en-dir", required=True)
args = ap.parse_args()

here_pt = os.path.join(os.path.dirname(os.path.abspath(__file__)), "locale", "pt_BR")
en = load_dir(args.en_dir)
pt = load_dir(here_pt)

total_en = total_faltam = 0
print(f"{'arquivo':28s} {'EN':>6s} {'PT':>6s} {'faltam':>7s}")
for fn, ek in en.items():
    pk = pt.get(fn, set())
    faltam = ek - pk
    total_en += len(ek); total_faltam += len(faltam)
    print(f"{fn:28s} {len(ek):6d} {len(pk):6d} {len(faltam):7d}" + ("  <-- FALTAM: " + ", ".join(sorted(faltam)[:5]) + ("..." if len(faltam) > 5 else "") if faltam else ""))
extras = {fn: (pk - en.get(fn, set())) for fn, pk in pt.items() if fn not in en}
for fn, ex in extras.items():
    if ex:
        print(f"[aviso] {fn} nao existe no EN (chaves extras: {len(ex)})")
cob = 100 * (1 - total_faltam / total_en) if total_en else 0
print(f"\nCobertura global: {cob:.1f}% ({total_en - total_faltam}/{total_en} chaves)")
sys.exit(1 if total_faltam else 0)
