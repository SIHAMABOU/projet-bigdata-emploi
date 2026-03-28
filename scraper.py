"""
scraper.py - Web Scraping d'offres d'emploi
Site : https://realpython.github.io/fake-jobs/
"""

import requests
from bs4 import BeautifulSoup
import csv
import json
import os
import time

BASE_URL = "https://realpython.github.io/fake-jobs/"

def scrape_jobs():
    print("[*] Connexion au site...")
    all_jobs = []

    try:
        res = requests.get(BASE_URL, timeout=10)
        res.encoding = "utf-8"
        soup = BeautifulSoup(res.text, "html.parser")
    except Exception as e:
        print(f"[ERREUR] Impossible d'accéder au site : {e}")
        return []

    offres = soup.select("div.card")
    print(f"[+] {len(offres)} offres trouvées")

    for offre in offres:
        titre_tag = offre.select_one("h2.title")
        titre = titre_tag.get_text(strip=True) if titre_tag else "N/A"

        entreprise_tag = offre.select_one("h3.subtitle")
        entreprise = entreprise_tag.get_text(strip=True) if entreprise_tag else "N/A"

        lieu_tag = offre.select_one("p.location")
        lieu = lieu_tag.get_text(strip=True) if lieu_tag else "N/A"

        date_tag = offre.select_one("time")
        date_iso = date_tag["datetime"] if date_tag and date_tag.has_attr("datetime") else "N/A"

        lien_tag = offre.select_one("a[href*='jobs']")
        lien = lien_tag["href"] if lien_tag else "N/A"

        categorie = detecter_categorie(titre)

        all_jobs.append({
            "titre": titre,
            "entreprise": entreprise,
            "lieu": lieu,
            "date": date_iso,
            "categorie": categorie,
            "lien": lien
        })

        time.sleep(0.05)

    return all_jobs


def detecter_categorie(titre):
    t = titre.lower()
    if any(k in t for k in ["software", "developer", "engineer", "python", "java", "data", "devops", "backend", "frontend"]):
        return "Tech & Informatique"
    elif any(k in t for k in ["manager", "director", "lead", "head", "chief"]):
        return "Management"
    elif any(k in t for k in ["designer", "ux", "ui", "graphic", "creative"]):
        return "Design"
    elif any(k in t for k in ["sales", "marketing", "seo", "content", "social"]):
        return "Marketing & Ventes"
    elif any(k in t for k in ["accountant", "finance", "analyst", "business"]):
        return "Finance & Analyse"
    elif any(k in t for k in ["support", "customer", "service", "help"]):
        return "Support Client"
    elif any(k in t for k in ["recruiter", "hr", "human", "talent"]):
        return "Ressources Humaines"
    else:
        return "Autre"


def save_csv(jobs, filename):
    if not jobs:
        return
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=jobs[0].keys())
        writer.writeheader()
        writer.writerows(jobs)
    print(f"[+] {len(jobs)} offres sauvegardées dans {filename}")


def save_json(jobs, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(jobs, f, ensure_ascii=False, indent=2)
    print(f"[+] JSON sauvegardé dans {filename}")


def clean_data(jobs):
    cleaned = [j for j in jobs if j["titre"] != "N/A" and j["entreprise"] != "N/A" and j["lieu"] != "N/A"]
    print(f"[+] Données nettoyées : {len(cleaned)}/{len(jobs)} offres conservées")
    return cleaned


if __name__ == "__main__":
    print("=== Démarrage du scraping des offres d'emploi ===")
    os.makedirs("data", exist_ok=True)

    jobs = scrape_jobs()

    save_csv(jobs, "data/jobs_raw.csv")
    save_json(jobs, "data/jobs_raw.json")

    cleaned = clean_data(jobs)
    save_csv(cleaned, "data/jobs_clean.csv")

    print(f"\n=== Terminé : {len(jobs)} offres brutes, {len(cleaned)} nettoyées ===")