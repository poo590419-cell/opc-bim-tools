#!/usr/bin/env python3
"""
OPC - Avancement Earned Value : SPI / CPI
SPI = EV/PV  (<1 = en retard) | CPI = EV/AC  (<1 = depassement cout)
Usage:
  python3 opc_avancement_spi_cpi.py --pv 100 --ev 83 --ac 86.5 --duree-prevue 180
Exemple Chrifia (rapports) : SPI 0.83 / CPI 0.96
"""
import argparse

def analyser(pv, ev, ac, duree_prevue=None, budget_total=None):
    if pv <= 0 or ac <= 0:
        raise SystemExit("PV et AC doivent etre > 0")
    spi = ev / pv
    cpi = ev / ac
    print(f"PV (prevu)    : {pv}")
    print(f"EV (acquis)   : {ev}")
    print(f"AC (cout reel): {ac}")
    print(f"SPI = EV/PV   : {spi:.2f}  -> {'EN RETARD' if spi < 1 else 'en avance / a l heure'}")
    print(f"CPI = EV/AC   : {cpi:.2f}  -> {'DEPASSEMENT COUT' if cpi < 1 else 'sous le budget'}")
    print(f"Ecart delai SV = EV-PV : {ev-pv:.2f}")
    print(f"Ecart cout  CV = EV-AC : {ev-ac:.2f}")
    if duree_prevue:
        prev = duree_prevue / spi if spi else float("inf")
        print(f"Duree prevue {duree_prevue} j -> duree estimee au rythme actuel : {prev:.0f} j (retard estime {prev-duree_prevue:.0f} j)")
    if budget_total:
        eac = budget_total / cpi if cpi else float("inf")
        print(f"Budget total {budget_total} -> cout final estime EAC : {eac:.0f} (ecart {eac-budget_total:.0f})")
    print("\nLecture OPC pro :")
    print("- SPI < 0.90 : plan de rattrapage obligatoire (ressources, sequences, heures sup.)")
    print("- CPI < 0.95 : alerte MOA, verifier situations / avenants, ne pas confondre avec validation technique (DET)")
    print("- Toujours dater l'indice : un SPI sans date ni perimetre (zone/lot) ne vaut rien.")
    return spi, cpi

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pv", type=float, default=100)
    ap.add_argument("--ev", type=float, default=83)
    ap.add_argument("--ac", type=float, default=86.5)
    ap.add_argument("--duree-prevue", type=float, default=None)
    ap.add_argument("--budget-total", type=float, default=None)
    a = ap.parse_args()
    analyser(a.pv, a.ev, a.ac, a.duree_prevue, a.budget_total)
