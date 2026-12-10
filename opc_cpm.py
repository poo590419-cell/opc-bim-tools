#!/usr/bin/env python3
"""
OPC - Chemin critique (CPM)
Usage:
  python3 opc_cpm.py
  python3 opc_cpm.py --json planning.json
Format JSON:
  {"taches":[{"id":"A","nom":"Terrassement","duree":5,"pred":[]}, ...]}
Sortie: ES/EF/LS/LF, marge totale, chemin critique.
Stdlib uniquement.
"""
import argparse, json, sys
from collections import defaultdict, deque

EXEMPLE = {"taches":[
    {"id":"A","nom":"Installation chantier","duree":3,"pred":[]},
    {"id":"B","nom":"Terrassement","duree":5,"pred":["A"]},
    {"id":"C","nom":"Fondations","duree":7,"pred":["B"]},
    {"id":"D","nom":"Structure R+1","duree":20,"pred":["C"]},
    {"id":"E","nom":"Maconnerie","duree":15,"pred":["D"]},
    {"id":"F","nom":"Reseaux / MEP brut","duree":10,"pred":["D"]},
    {"id":"G","nom":"Second oeuvre","duree":18,"pred":["E","F"]},
    {"id":"H","nom":"OPR / Reception","duree":4,"pred":["G"]},
]}

def calculer(data):
    taches = {t["id"]: t for t in data["taches"]}
    succ = defaultdict(list)
    for t in data["taches"]:
        for p in t.get("pred", []):
            succ[p].append(t["id"])
    # ordre topologique
    deg = {i: len(t.get("pred", [])) for i, t in taches.items()}
    q = deque([i for i, d in deg.items() if d == 0])
    ordre = []
    while q:
        n = q.popleft(); ordre.append(n)
        for s in succ[n]:
            deg[s] -= 1
            if deg[s] == 0: q.append(s)
    if len(ordre) != len(taches):
        raise SystemExit("Cycle detecte dans les predecesseurs")
    ES, EF = {}, {}
    for i in ordre:
        ES[i] = max([EF[p] for p in taches[i].get("pred", [])], default=0)
        EF[i] = ES[i] + taches[i]["duree"]
    duree_totale = max(EF.values())
    LS, LF = {}, {}
    for i in reversed(ordre):
        LF[i] = min([LS[s] for s in succ[i]], default=duree_totale)
        LS[i] = LF[i] - taches[i]["duree"]
    print(f"{'ID':<4} {'Tache':<28} {'Dur':>4} {'ES':>4} {'EF':>4} {'LS':>4} {'LF':>4} {'Marge':>6}  Critique")
    chemin = []
    for i in ordre:
        marge = LS[i] - ES[i]
        crit = marge == 0
        if crit: chemin.append(i)
        print(f"{i:<4} {taches[i]['nom'][:28]:<28} {taches[i]['duree']:>4} {ES[i]:>4} {EF[i]:>4} {LS[i]:>4} {LF[i]:>4} {marge:>6}  {'OUI' if crit else '-'}")
    print(f"\nDuree totale projet : {duree_totale} jours")
    print("Chemin critique     : " + " -> ".join(chemin))
    print("Regle OPC : toute tache critique qui glisse = projet qui glisse. Les autres ont une marge.")
    return {"duree_totale": duree_totale, "chemin_critique": chemin}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", help="fichier JSON planning")
    a = ap.parse_args()
    data = json.load(open(a.json, encoding="utf-8")) if a.json else EXEMPLE
    calculer(data)
