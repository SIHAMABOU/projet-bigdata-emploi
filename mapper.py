#!/usr/bin/env python3
import sys
import csv

def main():
    first_line = True
    reader = csv.reader(sys.stdin)

    for row in reader:
        if first_line:
            first_line = False
            if row and row[0].lower() == "titre":
                continue

        if len(row) < 5:
            continue

        try:
            titre      = row[0].strip()
            entreprise = row[1].strip()
            lieu       = row[2].strip()
            categorie  = row[4].strip()
        except IndexError:
            continue

        if not titre or not categorie:
            continue

        print("COUNT_CAT|" + categorie + "\t1")
        print("COUNT_ENT|" + entreprise + "\t1")

        ville = lieu.split(",")[0].strip() if "," in lieu else lieu
        if ville:
            print("COUNT_VILLE|" + ville + "\t1")

if __name__ == "__main__":
    main()