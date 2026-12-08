# Cosmologie cyclique et dimensions supplémentaires (Obrey)

Mémoire exploratoire sur un modèle d'Univers cyclique à six dimensions, avec calculs documentés.

**Statut :** non évalué par les pairs, aucune validation expérimentale revendiquée.
Rédigé par Titouan Aubret (Obrey) à partir d'une intuition personnelle, avec l'aide d'une IA pour la formalisation, les calculs et la mise en forme.

## Résumé
Une action effective à 6 dimensions (1 temps, S³ × S²) admet une famille exacte de cycles
a(t) = R [d + sqrt(d²-1) cos(t/R)] avec rayon compact constant. Les trois équations d'Einstein
indépendantes sont vérifiées. Le modèle n'est pas compatible avec les observations en l'état (voir Limites).

## Par où commencer
Lire `These_Obrey_Cosmologie_Cyclique.pdf` (35 pages). Le reste est complémentaire.

## Contenu des fichiers
**Mémoire principal**
- `These_Obrey_Cosmologie_Cyclique.pdf`
- `Addendum_Test_DESI.pdf` (confrontation à DESI DR2, déc. 2026)

**Annexes techniques (numérotées 01 à 05)**
- `01_Resultats_et_demonstrations.pdf`
- `02_Derivations_et_controles_symboliques.pdf`
- `03_Calculs_numeriques_et_controles.pdf`
- `04_Codes_de_calcul_et_reproduction.pdf` (listings des codes)
- `05_Donnees_figures_et_inventaire.pdf`

**Notes géométriques (boule pulsante sur une courbe en huit, rotations, six dimensions)**
- `Boule_pulsante_Transition_de_phase.pdf`
- `Boule_pulsante_Seuils_Demonstrations.pdf`
- `Etude_boule_pulsante_transitions_et_seuils.pdf`
- `Du_mouvement_a_la_sphere.pdf`
- `Rotations_et_symetries.pdf`
- `Pourquoi_six_dimensions.pdf`

**Vidéo pédagogique (scénario et notice, illustration et non simulation)**
- `01_Script_Du_point_au_modele.pdf`
- `02_Scenario_Un_univers_en_construction.pdf`
- `03_Lisez_moi_Un_univers_en_construction.pdf`

## Reproduire les vérifications
Python 3.10+ avec SymPy, mpmath, SciPy, NumPy (`pip install sympy mpmath scipy numpy`). Les listings et les instructions sont dans `04_Codes_de_calcul_et_reproduction.pdf`. Le test DESI est disponible séparément : `test_desi_lya.py`.

## Limites connues
- L'interaction matière-flux est construite pour obtenir la solution ; son origine microscopique n'est pas établie.
- Réglage de paramètres d'environ 1e-67 non expliqué.
- Exclu par la mesure BAO Lyman-α de DESI DR2 : D_M/D_H = 3,01 prédit contre 4,52 ± 0,08 mesuré (≈ 18σ). Voir `test_desi_lya.py`.
- Stabilité générale, histoire thermique et valeur effective de la constante de gravitation non traitées.
- Contrôles de reproduction réalisés par l'auteur, sans expertise indépendante.

## Citer
Aubret, T. (Obrey), *Cosmologie cyclique et dimensions supplémentaires*, v1.0, 2026. DOI : 10.5281/zenodo.24851886.

## Licence
Voir `LICENSE.md`.

## Contact
titouan.aubret@gmail.com
