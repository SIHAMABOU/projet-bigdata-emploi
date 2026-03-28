#!/usr/bin/env python3
import sys

def main():
    current_key = None
    total = 0

    results_cat   = {}
    results_ent   = {}
    results_ville = {}

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        parts = line.split("\t", 1)
        if len(parts) != 2:
            continue

        key, value = parts[0], parts[1]

        try:
            val = int(value)
        except ValueError:
            continue

        if key != current_key:
            if current_key is not None and total > 0:
                _store(current_key, total, results_cat, results_ent, results_ville)
            current_key = key
            total = val
        else:
            total += val

    if current_key is not None and total > 0:
        _store(current_key, total, results_cat, results_ent, results_ville)

    print("\n" + "="*55)
    print("  ANALYSE 1 : Nombre d'offres par categorie")
    print("="*55)
    for cat, nb in sorted(results_cat.items(), key=lambda x: x[1], reverse=True):
        bar = "*" * nb
        print("  " + cat.ljust(25) + " : " + str(nb).rjust(3) + " offre(s)  " + bar)

    print("\n" + "="*55)
    print("  ANALYSE 2 : Top 10 entreprises les plus actives")
    print("="*55)
    top_ent = sorted(results_ent.items(), key=lambda x: x[1], reverse=True)[:10]
    for ent, nb in top_ent:
        print("  " + ent.ljust(30) + " : " + str(nb).rjust(3) + " offre(s)")

    print("\n" + "="*55)
    print("  BONUS : Nombre d'offres par ville")
    print("="*55)
    for ville, nb in sorted(results_ville.items(), key=lambda x: x[1], reverse=True):
        print("  " + ville.ljust(30) + " : " + str(nb).rjust(3) + " offre(s)")

    print("\n" + "="*55)
    total_offres = sum(results_cat.values())
    print("  TOTAL OFFRES ANALYSEES : " + str(total_offres))
    print("="*55 + "\n")


def _store(key, total, results_cat, results_ent, results_ville):
    type_analyse, valeur = key.split("|", 1)
    if type_analyse == "COUNT_CAT":
        results_cat[valeur] = results_cat.get(valeur, 0) + total
    elif type_analyse == "COUNT_ENT":
        results_ent[valeur] = results_ent.get(valeur, 0) + total
    elif type_analyse == "COUNT_VILLE":
        results_ville[valeur] = results_ville.get(valeur, 0) + total


if __name__ == "__main__":
    main()

