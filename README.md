# Marching Cubes Reconstruction – TP Modélisation 3D

Ce projet implémente l'algorithme des **Marching Cubes** en Python, réalisé dans le cadre du **Master 2 Informatique et Mobilité** par **Oreste MUHIRWA GABO**.

L'objectif est d'extraire une **isosurface polygonale** à partir d'un champ scalaire défini sur une grille de voxels.

---

## 🚀 Aperçu des Résultats

L'algorithme a été testé sur plusieurs formes mathématiques.  
Les rendus sont générés avec **Plotly** et les captures d'écran sont stockées dans le dossier `assets/`.

### 1. Sphère
Reconstruction d'une sphère parfaite à partir de l'équation :

\[
x^2 + y^2 + z^2 = r^2
\]

![Sphère](assets/sphere.png)

### 2. Tore
Reconstruction d'un tore (forme non convexe) démontrant la gestion des topologies complexes.

![Tore](assets/tore.png)

---

## 🧠 Principes Théoriques

L'implémentation suit les concepts clés abordés dans le cours de **modélisation 3D** :

1. **Configuration Binaire (Page 41)**  
   Chaque cellule (voxel) est analysée selon l'état de ses **8 sommets** par rapport à une isovaleur.  
   Un index binaire (*configuration*) est généré.

2. **Table de Correspondance**  
   Le projet utilise la table simplifiée des **15 cas de base** des Marching Cubes afin d'identifier les triangles à générer.

3. **Interpolation Linéaire (Pages 42–43)**  
   Pour garantir une surface lisse, la position des sommets est calculée par interpolation linéaire :

   \[
   P = P_1 + \frac{isovalue - V_1}{V_2 - V_1}(P_2 - P_1)
   \]

---

## 🛠️ Installation et Utilisation

### Prérequis
- Python 3.8+
- NumPy
- Plotly
- Kaleido (export d'images)

### Installation
```bash
pip install numpy plotly kaleido
```

### Exécution
#### Lancez le script principal pour générer les visualisations :
python main.py
📂 Structure du Projet
```bash
.
├── main.py        # Script principal (algorithme + scènes de test)
├── rapport.tex    # Rapport LaTeX du TP
├── assets/        # Images générées (rendus)
└── README.md      # Documentation du projet
```

# 📝 Auteur
Oreste MUHIRWA GABO
Master 2 Informatique et Mobilité
# ℹ️ Remarque
Ce fichier est entièrement rédigé en Markdown (.md).
GitHub, PyCharm et VS Code interpréteront correctement les titres, équations, images et blocs de code pour un rendu clair et professionnel.

---

### ✅ How to use it (2 seconds)
1. Create a file called **`README.md`**
2. Paste **everything above**
3. Save  
4. GitHub / PyCharm will render it perfectly

If you want, I can:
- Simplify it for a **public GitHub repo**
- Adapt it to **teacher grading criteria**
- Add a **“Méthode / Résultats / Discussion”** academic structure
