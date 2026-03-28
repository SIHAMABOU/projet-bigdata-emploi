"""
visualisation.py - Visualisation des résultats MapReduce
Offres d'emploi - realpython.github.io/fake-jobs
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Données des résultats MapReduce ──────────────────────
categories = {
    "Autre": 62,
    "Tech & Informatique": 23,
    "Design": 8,
    "Management": 6,
    "Marketing & Ventes": 1
}

entreprises = {
    "Garcia PLC": 2,
    "Bush PLC": 1,
    "Brown-Ortiz": 1,
    "Spencer and Sons": 1,
    "Pierce-Long": 1,
    "Silva-King": 1,
    "Smith PLC": 1,
    "Adams-Brewer": 1,
    "Rivera and Sons": 1,
    "Thomas Group": 1,
}

# ── Couleurs ──────────────────────────────────────────────
COLORS = ["#2E75B6", "#1F4E79", "#70AD47", "#ED7D31", "#FFC000"]

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Analyse des Offres d'Emploi\nrealpython.github.io/fake-jobs",
             fontsize=16, fontweight="bold", color="#1F4E79")

# ── Graphique 1 : Barres horizontales par catégorie ───────
ax1 = axes[0, 0]
cats = list(categories.keys())
vals = list(categories.values())
bars = ax1.barh(cats, vals, color=COLORS, edgecolor="white", height=0.6)
ax1.set_title("Nombre d'offres par catégorie", fontweight="bold", color="#1F4E79")
ax1.set_xlabel("Nombre d'offres")
ax1.invert_yaxis()
for bar, val in zip(bars, vals):
    ax1.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
             str(val), va="center", fontweight="bold", color="#1F4E79")
ax1.set_xlim(0, max(vals) + 8)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(axis="x", alpha=0.3)

# ── Graphique 2 : Camembert par catégorie ─────────────────
ax2 = axes[0, 1]
wedges, texts, autotexts = ax2.pie(
    vals, labels=None, colors=COLORS,
    autopct="%1.1f%%", startangle=90,
    wedgeprops={"edgecolor": "white", "linewidth": 2},
    pctdistance=0.75
)
for autotext in autotexts:
    autotext.set_fontweight("bold")
    autotext.set_color("white")
    autotext.set_fontsize(9)
ax2.set_title("Répartition par catégorie (%)", fontweight="bold", color="#1F4E79")
legend_patches = [mpatches.Patch(color=COLORS[i], label=cats[i]) for i in range(len(cats))]
ax2.legend(handles=legend_patches, loc="lower center",
           bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=8)

# ── Graphique 3 : Top entreprises ─────────────────────────
ax3 = axes[1, 0]
ents = list(entreprises.keys())
ent_vals = list(entreprises.values())
bar_colors = ["#2E75B6" if v == max(ent_vals) else "#B8CCE4" for v in ent_vals]
bars3 = ax3.bar(range(len(ents)), ent_vals, color=bar_colors, edgecolor="white")
ax3.set_title("Top 10 entreprises recruteurs", fontweight="bold", color="#1F4E79")
ax3.set_ylabel("Nombre d'offres")
ax3.set_xticks(range(len(ents)))
ax3.set_xticklabels(ents, rotation=45, ha="right", fontsize=8)
ax3.set_ylim(0, max(ent_vals) + 0.5)
for bar, val in zip(bars3, ent_vals):
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
             str(val), ha="center", fontweight="bold", color="#1F4E79")
ax3.spines["top"].set_visible(False)
ax3.spines["right"].set_visible(False)
ax3.grid(axis="y", alpha=0.3)

# ── Graphique 4 : Résumé statistique ─────────────────────
ax4 = axes[1, 1]
ax4.axis("off")
stats = [
    ("Total offres analysées", "100"),
    ("Catégorie dominante", "Autre (62%)"),
    ("2ème catégorie", "Tech & Info (23%)"),
    ("Entreprise top", "Garcia PLC (2 offres)"),
    ("Villes uniques", "100"),
    ("Offres Tech Python", "10+"),
]
ax4.set_title("Résumé de l'analyse", fontweight="bold", color="#1F4E79")
y = 0.9
for label, value in stats:
    ax4.text(0.05, y, "▶  " + label + " :", transform=ax4.transAxes,
             fontsize=10, color="#595959")
    ax4.text(0.95, y, value, transform=ax4.transAxes,
             fontsize=10, fontweight="bold", color="#2E75B6", ha="right")
    ax4.axhline(y=y - 0.03, xmin=0.02, xmax=0.98,
                color="#E0E0E0", linewidth=0.8)
    y -= 0.15

plt.tight_layout()
plt.savefig("visualisation_resultats.png", dpi=150, bbox_inches="tight",
            facecolor="white")
plt.show()
print("[+] Visualisation sauvegardée : visualisation_resultats.png")


