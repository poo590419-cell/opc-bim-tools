#!/usr/bin/env python3
"""
OPC/BIM - Registre d'interfaces + squelette CR de reunion
Genere un CR Markdown propre a partir d'un JSON d'actions.
Usage: python3 registre_interfaces_cr.py [--json actions.json] [--sortie CR.md]
Sans argument : exemple de demonstration.
"""
import argparse, json, datetime

EXEMPLE = {
  "projet": "Projet exemple - 108 villas (structure type Chrifia)",
  "reunion": "Reunion OPC hebdomadaire",
  "date": str(datetime.date.today()),
  "participants": ["MOA", "MOE/DET", "OPC", "Entreprises lots GO / MEP / Second oeuvre"],
  "actions": [
    {"id": "A01", "sujet": "Chemin critique zone A : structure en retard", "responsable": "Entreprise GO", "echeance": "J+7", "statut": "En cours", "type": "OPC"},
    {"id": "A02", "sujet": "Clash MEP/structure niveau R+1 - rapport BCF 12", "responsable": "Coord. BIM", "echeance": "J+3", "statut": "Ouvert", "type": "BIM"},
    {"id": "A03", "sujet": "Validation technique solution reprise - HORS OPC", "responsable": "DET/MOE", "echeance": "J+5", "statut": "A valider", "type": "DET"},
  ]
}

def generer(data):
    lignes = []
    lignes.append(f"# CR - {data['reunion']}")
    lignes.append(f"\n**Projet :** {data['projet']}  \n**Date :** {data['date']}  \n**Participants :** {', '.join(data['participants'])}")
    lignes.append("\n## Registre des actions / interfaces\n")
    lignes.append("| ID | Type | Sujet | Responsable | Echeance | Statut |")
    lignes.append("|---|---|---|---|---|---|")
    for a in data["actions"]:
        lignes.append(f"| {a['id']} | {a['type']} | {a['sujet']} | {a['responsable']} | {a['echeance']} | {a['statut']} |")
    lignes.append("\n## Frontieres a respecter (rappel pro)")
    lignes.append("- **OPC** : temps, interfaces, coactivite, recalages. Ne valide pas la technique.")
    lignes.append("- **DET/MOE** : contenu, conformite, contrat, validation technique.")
    lignes.append("- **BIM Coordinator** : maquette federee, clashs BCF, QA/QC. Un clash resolu != planning tenu.")
    lignes.append("- **AMO** : conseille le MOA, ne decide pas a sa place.")
    lignes.append("\n## Prochaine reunion\n- Revue des actions ouvertes, recalage planning, chemin critique actualise.")
    return "\n".join(lignes) + "\n"

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--sortie", default="CR_exemple.md")
    a = ap.parse_args()
    data = json.load(open(a.json, encoding="utf-8")) if a.json else EXEMPLE
    txt = generer(data)
    open(a.sortie, "w", encoding="utf-8").write(txt)
    print(txt)
    print(f"[OK] Fichier genere : {a.sortie}")
