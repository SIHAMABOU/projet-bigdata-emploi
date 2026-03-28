#  Projet Big Data — Analyse d'Offres d'Emploi

## Description
Pipeline complet Big Data : Web Scraping → HDFS → MapReduce → Visualisation

## Stack technique
- **Web Scraping** : Python, BeautifulSoup
- **Stockage** : Hadoop HDFS (Docker)
- **Traitement** : MapReduce (mapper.py + reducer.py)
- **Visualisation** : Matplotlib

## Site scrapé
https://realpython.github.io/fake-jobs/

## Structure du projet
```
projet-bigdata-emploi/
├── scraper.py           ← Web scraping
├── mapper.py            ← MapReduce Mapper
├── reducer.py           ← MapReduce Reducer
├── pipeline.py          ← Pipeline automatisé
├── visualisation.py     ← Visualisation résultats
├── docker-compose.yml   ← Cluster Hadoop
└── data/
    ├── jobs_raw.csv
    └── jobs_clean.csv
```

## Résultats
- **100 offres** collectées
- **Tech & Informatique** : 23 offres
- **Design** : 8 offres
- **Management** : 6 offres

## Lancer le projet
```bash
# 1. Démarrer Hadoop
docker-compose up -d

# 2. Lancer le pipeline complet
python pipeline.py
```