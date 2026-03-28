"""
pipeline.py - Pipeline complet automatisé
Web Scraping → HDFS → MapReduce → Visualisation
"""

import subprocess
import sys
import os

def run(cmd, description):
    print("\n" + "="*55)
    print("  " + description)
    print("="*55)
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print("[ERREUR] Echec : " + description)
        sys.exit(1)
    print("[OK] " + description + " termine !")

def main():
    print("\n" + "="*55)
    print("  PIPELINE BIG DATA - OFFRES D'EMPLOI")
    print("  Web Scraping -> HDFS -> MapReduce -> Visualisation")
    print("="*55)

    # ── ÉTAPE 1 : Web Scraping ────────────────────────────
    run("python scraper.py", "ETAPE 1 : Web Scraping")

    # ── ÉTAPE 2 : Charger dans HDFS ───────────────────────
    print("\n" + "="*55)
    print("  ETAPE 2 : Chargement dans HDFS")
    print("="*55)

    # Créer les dossiers HDFS
    cmds_hdfs = [
        "docker exec namenode hdfs dfs -rm -r -f /projet/emploi",
        "docker exec namenode hdfs dfs -mkdir -p /projet/emploi/raw",
        "docker exec namenode hdfs dfs -mkdir -p /projet/emploi/clean",
        "docker exec namenode hdfs dfs -mkdir -p /projet/emploi/output",
    ]
    for cmd in cmds_hdfs:
        subprocess.run(cmd, shell=True)

    # Copier fichiers vers conteneur
    subprocess.run("docker cp data/jobs_raw.csv namenode:/tmp/jobs_raw.csv", shell=True)
    subprocess.run("docker cp data/jobs_clean.csv namenode:/tmp/jobs_clean.csv", shell=True)

    # Charger dans HDFS
    subprocess.run("docker exec namenode hdfs dfs -put /tmp/jobs_raw.csv /projet/emploi/raw/", shell=True)
    subprocess.run("docker exec namenode hdfs dfs -put /tmp/jobs_clean.csv /projet/emploi/clean/", shell=True)

    # Vérification
    print("\n[HDFS] Verification des fichiers :")
    subprocess.run("docker exec namenode hdfs dfs -ls /projet/emploi/raw", shell=True)
    subprocess.run("docker exec namenode hdfs dfs -ls /projet/emploi/clean", shell=True)
    print("[OK] Chargement HDFS termine !")

    # ── ÉTAPE 3 : MapReduce ───────────────────────────────
    print("\n" + "="*55)
    print("  ETAPE 3 : Traitement MapReduce")
    print("="*55)

    # Copier les scripts
    subprocess.run("docker cp mapper.py namenode:/tmp/mapper.py", shell=True)
    subprocess.run("docker cp reducer.py namenode:/tmp/reducer.py", shell=True)

    # Lancer MapReduce et sauvegarder les résultats
    mapreduce_cmd = (
        "docker exec namenode bash -c "
        "\"hdfs dfs -cat /projet/emploi/clean/jobs_clean.csv "
        "| python3 /tmp/mapper.py | sort | python3 /tmp/reducer.py\""
    )
    result = subprocess.run(mapreduce_cmd, shell=True,
                            capture_output=True, text=True)
    
    print(result.stdout)

    # Sauvegarder résultats dans un fichier
    with open("resultats_mapreduce.txt", "w", encoding="utf-8") as f:
        f.write(result.stdout)
    print("[OK] Resultats sauvegardes dans resultats_mapreduce.txt")

    # ── ÉTAPE 4 : Visualisation ───────────────────────────
    run("python visualisation.py", "ETAPE 4 : Visualisation")

    # ── RÉSUMÉ FINAL ──────────────────────────────────────
    print("\n" + "="*55)
    print("  PIPELINE TERMINE AVEC SUCCES !")
    print("="*55)
    print("  Fichiers generes :")
    print("  - data/jobs_raw.csv")
    print("  - data/jobs_clean.csv")
    print("  - data/jobs_raw.json")
    print("  - resultats_mapreduce.txt")
    print("  - visualisation_resultats.png")
    print("="*55 + "\n")

if __name__ == "__main__":
    main()
