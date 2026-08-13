import tkinter as tk
from tkinter import ttk, messagebox
import random

# Données : (nom, type d'effet, valeur effet %, split en Or/Dégâts)
raretes = [
    ("Common",    "Or/Dégâts", 5,   True),
    ("Uncommon",  "Prestige",  10,  False),
    ("Rare",      "Or/Dégâts", 15,  True),
    ("Epic",      "Prestige",  25,  False),
    ("Legendary", "Or/Dégâts", 50,  True),
    ("Mythic",    "Or/Dégâts", 100, True),
]

# Probabilités d'obtention des runes selon un % de "rareté"; dans l'ordre : Common, Uncommon, Rare, Epic, Legendary, Mythic
chances: dict[int, tuple[float, float, float, float, float, float]] = {
                                            0: (75, 20, 5, 0, 0, 0),
                                            10: (52.2, 35, 10, 10, 0.6, 0.2),
                                            20: (29.4, 50, 15, 4, 1.2, 0.4),
                                            30: (10, 61.6, 20, 6, 1.8, 0.6),
                                            40: (10, 53.8, 25, 8, 2.4, 0.8),
                                            50: (10, 46, 30, 10, 3, 1),
                                            60: (10, 38.2, 35, 12, 3.6, 1.2),
                                            70: (10, 26.5, 42.5, 15, 4.5, 1.5),
                                            80: (10, 18.7, 47.5, 17, 5.1, 1.7),
                                            90: (10, 10.9, 52.5, 19, 5.7, 1.9),
                                            100: (10, 10, 50.6, 21, 6.3, 2.1) }


 
 
entrees_runes = {}
 
# Répartition Or/Dégâts des runes "Or/Dégâts" obtenues à l'ouverture : c'est une
# règle fixe du jeu (non modifiable par le joueur). Ajuste cette valeur si la
# vraie répartition du jeu n'est pas 50/50.
RATIO_OR = 0.5
 
# ---------------------------------------------------------------------------
# Moteur de simulation
# ---------------------------------------------------------------------------
 
def repartition_attendue(palier, nb_runes):
    """Valeur attendue (espérance) du nombre de runes de chaque rareté obtenues
    en ouvrant `nb_runes` runes au palier donné.
 
    Les probabilités de `chances` sont normalisées sur 100 par sécurité: certains
    paliers (10 et 70 dans les données actuelles) ne totalisent pas exactement 100%.
    """
    probas = chances[palier]
    total = sum(probas)
    resultat = {}
    for (nom, effet, valeur, has_split), p in zip(raretes, probas):
        p_normalisee = p / total if total else 0
        resultat[nom] = nb_runes * p_normalisee
    return resultat
 
 
def runes_deja_possedees():
    """Lit les quantités saisies par l'utilisateur dans le cadre du haut."""
    resultat = {}
    for nom, effet, valeur, has_split in raretes:
        try:
            if has_split:
                nb_or = float(entrees_runes[nom][0].get() or 0)
                nb_degats = float(entrees_runes[nom][1].get() or 0)
                resultat[nom] = (nb_or, nb_degats)
            else:
                nb = float(entrees_runes[nom].get() or 0)
                resultat[nom] = nb
        except ValueError:
            resultat[nom] = (0.0, 0.0) if has_split else 0.0
    return resultat
 
 
def fusionner_effectifs(deja_possedees, attendues):
    """Additionne runes déjà possédées + runes attendues à l'ouverture.
    Les runes 'Or/Dégâts' obtenues à l'ouverture sont réparties selon RATIO_OR
    (répartition fixe du jeu, non modifiable)."""
    fusion = {}
    for nom, effet, valeur, has_split in raretes:
        if has_split:
            or_possede, degats_possede = deja_possedees.get(nom, (0, 0))
            attendu_total = attendues.get(nom, 0)
            or_attendu = attendu_total * RATIO_OR
            degats_attendu = attendu_total * (1 - RATIO_OR)
            fusion[nom] = (or_possede + or_attendu, degats_possede + degats_attendu)
        else:
            possede = deja_possedees.get(nom, 0)
            attendu = attendues.get(nom, 0)
            fusion[nom] = possede + attendu
    return fusion
 
 
def calculer_stats(effectifs):
    """Calcule les bonus finaux (%) pour Or, Dégâts et Prestige à partir d'un
    dict {nom_rareté: quantité}.
 
    Règle : au sein d'une même rareté, les runes s'additionnent (X% + X%).
    Entre raretés différentes, les bonus se multiplient entre eux ((1+X%)*(1+Y%))."""
    mult_or = 1.0
    mult_degats = 1.0
    mult_prestige = 1.0
 
    for nom, effet, valeur, has_split in raretes:
        qte = effectifs.get(nom, 0)
        if has_split:
            qte_or, qte_degats = qte
            mult_or *= (1 + (qte_or * valeur) / 100)
            mult_degats *= (1 + (qte_degats * valeur) / 100)
        else:
            mult_prestige *= (1 + (qte * valeur) / 100)
 
    return {
        "or": (mult_or - 1) * 100,
        "degats": (mult_degats - 1) * 100,
        "prestige": (mult_prestige - 1) * 100,
    }
 
 
def score_pour_priorite(stats, priorite):
    if priorite == "Or":
        return stats["or"]
    if priorite == "Dégâts":
        return stats["degats"]
    if priorite == "Prestige":
        return stats["prestige"]
    return stats["or"] + stats["degats"] + stats["prestige"]  # Global
 
 
def evaluer_tous_les_paliers(nb_runes):
    deja = runes_deja_possedees()
    resultats = []
    for palier in sorted(chances.keys()):
        attendues = repartition_attendue(palier, nb_runes)
        fusion = fusionner_effectifs(deja, attendues)
        stats = calculer_stats(fusion)
        resultats.append({"palier": palier, **stats})
    return resultats
 
 
def recuperer_valeurs():
    resultats = []
    for nom, effet, valeur, has_split in raretes:
        if has_split:
            nb_or = entrees_runes[nom][0].get()
            nb_degats = entrees_runes[nom][1].get()
            resultats.append(f"{nom}: {nb_or} rune(s) Or / {nb_degats} rune(s) Dégâts")
        else:
            nb = entrees_runes[nom].get()
            resultats.append(f"{nom}: {nb} rune(s)")
    messagebox.showinfo("Runes possédées", "\n".join(resultats))
 
 
def calculer_stats_actuelles():
    """Calcule et affiche les bonus de stats issus uniquement des runes déjà
    possédées, sans tenir compte d'une éventuelle ouverture de runes."""
    deja = runes_deja_possedees()
    stats = calculer_stats(deja)
    label_stats_actuelles.config(
        text=(
            f"Or : +{stats['or']:.1f}%   |   "
            f"Dégâts : +{stats['degats']:.1f}%   |   "
            f"Prestige : +{stats['prestige']:.1f}%"
        )
    )
 
 
def lancer_simulation():
    try:
        nb_runes = float(entree_nb_ouvrir.get() or 0)
    except ValueError:
        messagebox.showerror("Erreur", "Le nombre de runes à ouvrir doit être un nombre.")
        return
 
    if nb_runes < 0:
        messagebox.showerror("Erreur", "Le nombre de runes à ouvrir doit être positif.")
        return
 
    priorite = var_priorite.get()
 
    resultats = evaluer_tous_les_paliers(nb_runes)
    for res in resultats:
        res["score"] = score_pour_priorite(res, priorite)
    resultats.sort(key=lambda r: r["score"], reverse=True)
 
    # Vider le tableau avant de le remplir
    for item in arbre.get_children():
        arbre.delete(item)
 
    for i, res in enumerate(resultats):
        valeurs = (
            res["palier"],
            f"{res['or']:.1f}%",
            f"{res['degats']:.1f}%",
            f"{res['prestige']:.1f}%",
            f"{res['score']:.1f}",
        )
        tag = "meilleur" if i == 0 else ""
        arbre.insert("", "end", values=valeurs, tags=(tag,))
 
    meilleur = resultats[0]
    label_meilleur.config(
        text=(
            f"Palier optimal : {meilleur['palier']}  "
            f"(Or +{meilleur['or']:.1f}% | Dégâts +{meilleur['degats']:.1f}% | "
            f"Prestige +{meilleur['prestige']:.1f}% | Score {priorite} : {meilleur['score']:.1f})"
        )
    )
 
 
# --- Fenêtre principale ---
fenetre = tk.Tk()
fenetre.title("Rune Optimizer")
fenetre.geometry("620x820")
 
cadre = ttk.LabelFrame(fenetre, text="Nombre de runes possédées par rareté", padding=10)
cadre.pack(fill="both", expand=True, padx=10, pady=10)
 
for i, (nom, effet, valeur, has_split) in enumerate(raretes):
    ttk.Label(cadre, text=nom, font=("Segoe UI", 9, "bold")).grid(
        row=i, column=0, sticky="w", padx=(0, 10), pady=4
    )
 
    if has_split:
        entree_or = ttk.Entry(cadre, width=5)
        entree_or.insert(0, "0")
        entree_or.grid(row=i, column=1, pady=4, sticky="w")
        ttk.Label(cadre, text="Or").grid(row=i, column=2, sticky="w", padx=(2, 10))
 
        entree_degats = ttk.Entry(cadre, width=5)
        entree_degats.insert(0, "0")
        entree_degats.grid(row=i, column=3, pady=4, sticky="w")
        ttk.Label(cadre, text="Dégâts").grid(row=i, column=4, sticky="w", padx=(2, 10))
 
        entrees_runes[nom] = (entree_or, entree_degats)
 
        ttk.Label(cadre, text=f"(+{valeur}%)").grid(row=i, column=5, sticky="w", pady=4)
    else:
        entree_unique = ttk.Entry(cadre, width=5)
        entree_unique.insert(0, "0")
        entree_unique.grid(row=i, column=1, pady=4, sticky="w")
        ttk.Label(cadre, text=effet).grid(row=i, column=2, sticky="w", padx=(2, 10))
 
        entrees_runes[nom] = entree_unique
 
        ttk.Label(cadre, text=f"(+{valeur}%)").grid(row=i, column=5, sticky="w", pady=4)
 
bouton_afficher = ttk.Button(fenetre, text="Afficher mes runes", command=recuperer_valeurs)
bouton_afficher.pack(pady=(0, 10))
 
# --- Statistiques actuelles (avant simulation) ---
cadre_stats_actuelles = ttk.LabelFrame(fenetre, text="Mes statistiques actuelles", padding=10)
cadre_stats_actuelles.pack(fill="both", expand=True, padx=10, pady=(0, 10))
 
label_stats_actuelles = ttk.Label(
    cadre_stats_actuelles,
    text="Clique sur \"Calculer mes stats\" pour voir tes bonus actuels.",
)
label_stats_actuelles.pack(side="left", padx=(0, 10))
 
bouton_stats_actuelles = ttk.Button(
    cadre_stats_actuelles, text="Calculer mes stats", command=calculer_stats_actuelles
)
bouton_stats_actuelles.pack(side="right")
 
# --- Paramètres de simulation ---
frame_n = ttk.LabelFrame(fenetre, text="Paramètres de la simulation", padding=10)
frame_n.pack(fill="both", expand=True, padx=10, pady=10)
 
ttk.Label(frame_n, text="Nombre de runes à ouvrir :").grid(row=0, column=0, sticky="w", padx=4, pady=4)
entree_nb_ouvrir = ttk.Entry(frame_n, width=10)
entree_nb_ouvrir.insert(0, "1000")
entree_nb_ouvrir.grid(row=0, column=1, padx=4, pady=4, sticky="w")
 
ttk.Label(frame_n, text="Stat à maximiser :").grid(row=1, column=0, sticky="w", padx=4, pady=4)
var_priorite = tk.StringVar(value="Global (somme)")
combo_priorite = ttk.Combobox(
    frame_n, textvariable=var_priorite, state="readonly", width=15,
    values=["Global (somme)", "Or", "Dégâts", "Prestige"],
)
combo_priorite.grid(row=1, column=1, padx=4, pady=4, sticky="w")
 
bouton_simuler = ttk.Button(fenetre, text="Lancer la simulation", command=lancer_simulation)
bouton_simuler.pack(pady=(0, 10))
 
# --- Résultats de la simulation ---
cadre_resultats = ttk.LabelFrame(fenetre, text="Simulation : comparatif par palier", padding=10)
cadre_resultats.pack(fill="both", expand=True, padx=10, pady=(0, 10))
 
colonnes = ("palier", "or", "degats", "prestige", "score")
arbre = ttk.Treeview(cadre_resultats, columns=colonnes, show="headings", height=11)
arbre.heading("palier", text="Palier")
arbre.heading("or", text="Or")
arbre.heading("degats", text="Dégâts")
arbre.heading("prestige", text="Prestige")
arbre.heading("score", text="Score")
for col in colonnes:
    arbre.column(col, anchor="center", width=90)
arbre.tag_configure("meilleur", background="#d6f5d6")
arbre.pack(fill="both", expand=True)
 
label_meilleur = ttk.Label(cadre_resultats, text="Lance la simulation pour voir le palier optimal.", font=("Segoe UI", 9, "bold"))
label_meilleur.pack(pady=(8, 0))
 
fenetre.mainloop()
 
