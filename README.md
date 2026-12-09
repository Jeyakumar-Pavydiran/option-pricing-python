# Option Pricing Lab — Python

## Présentation du projet

Projet de finance quantitative consacré à la valorisation des
produits dérivés financiers et à l'application de méthodes
numériques en Python.

Ce projet étudie la valorisation des options européennes,
américaines et asiatiques à travers trois principales approches :
le modèle de Black-Scholes, les simulations de Monte-Carlo et
le modèle binomial de Cox-Ross-Rubinstein (CRR).

Il intègre également le calcul des grecques, l'analyse de
sensibilité, les techniques de réduction de variance ainsi
que l'étude de la convergence numérique des modèles.

**Technologies utilisées :** Python, NumPy, SciPy et Matplotlib.

## 1. Modèles et méthodes

### 1.1. Valorisation des options

- Options européennes (Call et Put) : modèle de Black-Scholes
  et simulations de Monte-Carlo.
- Options américaines (Call et Put) : modèle binomial de
  Cox-Ross-Rubinstein (CRR).
- Options asiatiques (Call et Put) : simulations de Monte-Carlo
  fondées sur un mouvement brownien géométrique, avec prix
  d'exercice fixe et moyenne arithmétique des prix observés.

### 1.2. Analyse de sensibilité

Calcul analytique des grecques pour les options européennes :

- Delta : sensibilité au prix du sous-jacent.
- Gamma : sensibilité du Delta au prix du sous-jacent.
- Vega : sensibilité à la volatilité.
- Theta : sensibilité au passage du temps.
- Rho : sensibilité au taux d'intérêt.

Le Vega et le Rho sont exprimés par point de pourcentage,
tandis que le Theta est exprimé par jour calendaire.

### 1.3. Méthodes numériques et statistiques

- Simulation de trajectoires du sous-jacent.
- Réduction de variance par variables antithétiques pour
  la valorisation des options européennes par Monte-Carlo.
- Estimation des erreurs standards.
- Construction d'intervalles de confiance approximatifs à 95 %.
- Analyse de la convergence numérique.

### 1.4. Visualisation des résultats

Les représentations graphiques sont réalisées avec Matplotlib :

- Profils de gains à maturité (payoffs).
- Trajectoires simulées du sous-jacent.
- Graphiques de convergence numérique.

## 2. Structure du projet

| Fichier | Description |
|---|---|
| `pricing.py` | Implémentation des modèles de valorisation |
| `main.py` | Exécution des exemples et génération des graphiques |
| `verification.py` | Vérification des valeurs de référence et des relations de valorisation |
| `requirements.txt` | Liste des dépendances Python |
| `README.md` | Documentation du projet |

## 3. Installation et exécution

Installation des bibliothèques nécessaires :

```bash
python -m pip install -r requirements.txt
```

Exécution des modèles et génération des graphiques :

```bash
python main.py
```

Exécution des tests de vérification :

```bash
python verification.py
```

## 4. Hypothèses de modélisation

Les modèles reposent sur les hypothèses suivantes :

- Prix initial du sous-jacent, prix d'exercice, maturité
  et volatilité strictement positifs.
- Taux d'intérêt, volatilité et taux de dividende continu
  constants.
- Dynamique du sous-jacent suivant un mouvement brownien
  géométrique sous la probabilité risque-neutre.
- Absence de coûts de transaction.
- Observation discrète des prix pour les options asiatiques.

## 5. Limites du projet

- Les paramètres utilisés sont illustratifs et ne sont pas
  calibrés sur des données de marché réelles.
- Les intervalles de confiance de Monte-Carlo sont approximatifs.
- Les erreurs standards associées aux variables antithétiques
  sont calculées à partir des moyennes de paires indépendantes.
- Une graine aléatoire fixe est utilisée pour le graphique
  de convergence afin de garantir la reproductibilité
  des résultats.

Ce projet s'inscrit dans une démarche pédagogique visant
à approfondir les méthodes de valorisation des produits
dérivés et leur implémentation numérique en Python.
Il ne constitue pas un outil de valorisation destiné
à un environnement de production.
