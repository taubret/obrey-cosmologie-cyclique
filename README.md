# Cosmologie cyclique et dimensions supplémentaires (Obrey)

Mémoire exploratoire sur un modèle d'Univers cyclique à six dimensions, avec calculs documentés.

**Statut :** non évalué par les pairs, aucune validation expérimentale revendiquée.
Rédigé par Titouan Aubret (Obrey) à partir d'une intuition personnelle, avec l'aide d'une IA pour la formalisation, les calculs et la mise en forme.

## Résumé
Une action effective à 6 dimensions (1 temps, S³ × S²) admet une famille exacte de cycles
a(t) = R [d + sqrt(d²-1) cos(t/R)] avec rayon compact constant. Les trois équations d'Einstein
indépendantes sont vérifiées. Le modèle n'est pas compatible avec les observations en l'état (voir Limites).

## Contenu
- `these/` : mémoire principal (35 p.)
- `notes-geometriques/` : boule pulsante sur un huit, rotations et symétries, six dimensions
- `annexes/` : résultats et démonstrations, dérivations symboliques, calculs numériques, codes, données
- `video/` : scénario et notice de l'animation pédagogique (illustration, pas une simulation)
- `code/` : scripts de vérification (à ajouter, voir `code/LISEZ_MOI.md`)

## Reproduire les vérifications
Python 3.10+ avec SymPy, mpmath, SciPy, NumPy (`pip install sympy mpmath scipy numpy`), puis lancer les scripts décrits dans `annexes/04_Codes_de_calcul_et_reproduction.pdf`.

## Limites connues
- L'interaction matière-flux est construite pour obtenir la solution ; son origine microscopique n'est pas établie.
- Réglage de paramètres d'environ 1e-67 non expliqué.
- H(z=2)/H0 = 1,73 contre 3,03 pour le modèle standard.
- Stabilité générale, histoire thermique et valeur effective de la constante de gravitation non traitées.
- Contrôles de reproduction réalisés par l'auteur, sans expertise indépendante.

## Citer
Aubret, T. (Obrey), *Cosmologie cyclique et dimensions supplémentaires*, v1.0, 2026. DOI : à compléter après dépôt Zenodo.

## Licence
Voir `LICENSE.md`.

## Contact
titouan.aubret@gmail.com
