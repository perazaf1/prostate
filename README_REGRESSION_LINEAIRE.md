# 📊 La Régression Linéaire : Guide Complet

## Table des matières

1. [Introduction](#introduction)
2. [Principe de la Régression Linéaire](#principe-de-la-régression-linéaire)
3. [À quoi ça sert ?](#à-quoi-ça-sert-)
4. [Comment calculer une régression linéaire](#comment-calculer-une-régression-linéaire)
5. [Application à notre exemple : Données Prostate](#application-à-notre-exemple--données-prostate)
6. [Interprétation des résultats](#interprétation-des-résultats)
7. [Diagnostic du modèle](#diagnostic-du-modèle)
8. [Limites et extensions](#limites-et-extensions)

---

## Introduction

La **régression linéaire** est l'une des techniques statistiques les plus fondamentales et les plus utilisées en science des données. Elle permet de modéliser la relation entre une variable **dépendante** (ce qu'on cherche à prédire) et une ou plusieurs variables **indépendantes** (les prédicteurs).

---

## Principe de la Régression Linéaire

### 🎯 Définition

La régression linéaire simple cherche à établir une **relation linéaire** entre deux variables :
- **Y** : la variable dépendante (ou variable à expliquer)
- **X** : la variable indépendante (ou variable explicative)

### 📐 Le Modèle Mathématique

Le modèle de régression linéaire simple s'écrit :

$$Y = \beta_0 + \beta_1 X + \epsilon$$

Où :
| Symbole | Signification |
|---------|---------------|
| $Y$ | Variable dépendante (ce qu'on veut prédire) |
| $X$ | Variable indépendante (le prédicteur) |
| $\beta_0$ | **Ordonnée à l'origine** (intercept) - valeur de Y quand X = 0 |
| $\beta_1$ | **Pente** de la droite - variation de Y pour une unité de X |
| $\epsilon$ | **Terme d'erreur** - représente la variabilité non expliquée |

### 📈 Représentation Graphique

```
    Y
    │     ╱
    │    ╱  • •
    │   ╱ •   •
    │  ╱•  •
    │ ╱  •
    │╱ •
    β₀─────────────── X
        ↑
       pente = β₁
```

La droite de régression est celle qui **minimise la somme des carrés des écarts** entre les points observés et les points prédits par le modèle.

### 🔑 Hypothèses du Modèle

Pour que la régression linéaire soit valide, plusieurs hypothèses doivent être respectées :

1. **Linéarité** : La relation entre X et Y est linéaire
2. **Indépendance** : Les observations sont indépendantes les unes des autres
3. **Homoscédasticité** : La variance des erreurs est constante
4. **Normalité** : Les erreurs suivent une distribution normale
5. **Absence de multicolinéarité** (pour la régression multiple)

---

## À quoi ça sert ?

### 🎯 Objectifs Principaux

#### 1. **Prédiction**
Estimer la valeur de Y pour une nouvelle observation de X.

> *Exemple* : Prédire le niveau de PSA d'un patient en fonction du volume de sa tumeur.

#### 2. **Explication**
Comprendre et quantifier l'effet d'une variable X sur Y.

> *Exemple* : Déterminer de combien augmente le PSA lorsque le volume tumoral augmente d'une unité.

#### 3. **Identification de relations**
Détecter si une relation statistiquement significative existe entre X et Y.

### 📋 Domaines d'Application

| Domaine | Application |
|---------|-------------|
| **Médecine** | Prédire l'évolution d'une maladie en fonction de biomarqueurs |
| **Finance** | Estimer le rendement d'un actif en fonction du marché |
| **Marketing** | Prédire les ventes en fonction des dépenses publicitaires |
| **Immobilier** | Estimer le prix d'un bien en fonction de sa surface |
| **Sciences** | Modéliser des phénomènes physiques, chimiques, biologiques |

### ✅ Avantages

- Simple à comprendre et à interpréter
- Calcul rapide
- Fournit des mesures de significativité statistique
- Base pour des modèles plus complexes

### ⚠️ Limitations

- Ne capture que les relations **linéaires**
- Sensible aux **valeurs aberrantes** (outliers)
- Nécessite le respect des hypothèses du modèle

---

## Comment calculer une régression linéaire

### 📊 Méthode des Moindres Carrés Ordinaires (MCO)

L'objectif est de trouver les valeurs de $\beta_0$ et $\beta_1$ qui **minimisent** la somme des carrés des résidus (SCR) :

$$SCR = \sum_{i=1}^{n} (y_i - \hat{y}_i)^2 = \sum_{i=1}^{n} (y_i - \beta_0 - \beta_1 x_i)^2$$

### 🔢 Formules de Calcul

#### Coefficient de pente $\beta_1$

$$\hat{\beta}_1 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^{n} (x_i - \bar{x})^2} = \frac{Cov(X,Y)}{Var(X)}$$

Ou de manière équivalente :

$$\hat{\beta}_1 = r_{xy} \times \frac{s_y}{s_x}$$

Où :
- $r_{xy}$ = coefficient de corrélation de Pearson entre X et Y
- $s_x$ = écart-type de X
- $s_y$ = écart-type de Y

#### Ordonnée à l'origine $\beta_0$

$$\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}$$

Où $\bar{x}$ et $\bar{y}$ sont les moyennes de X et Y.

### 📏 Mesures de Qualité du Modèle

#### 1. Coefficient de Détermination R²

Le **R²** mesure la proportion de la variance de Y expliquée par le modèle :

$$R^2 = 1 - \frac{SCR}{SCT} = \frac{SCE}{SCT}$$

Où :
- **SCR** (Somme des Carrés des Résidus) : $\sum (y_i - \hat{y}_i)^2$
- **SCT** (Somme des Carrés Totaux) : $\sum (y_i - \bar{y})^2$
- **SCE** (Somme des Carrés Expliqués) : $\sum (\hat{y}_i - \bar{y})^2$

**Interprétation :**
| Valeur de R² | Interprétation |
|--------------|----------------|
| R² = 1 | Ajustement parfait (100% de variance expliquée) |
| R² > 0.7 | Bon modèle |
| 0.5 < R² < 0.7 | Modèle acceptable |
| R² < 0.5 | Modèle limité |
| R² = 0 | Le modèle n'explique rien |

**Relation avec la corrélation :** Pour la régression linéaire simple :
$$R^2 = r^2$$

#### 2. Erreur Standard des Résidus

$$SE = \sqrt{\frac{SCR}{n-2}} = \sqrt{\frac{\sum (y_i - \hat{y}_i)^2}{n-2}}$$

### 🧪 Tests d'Hypothèses

#### Test de significativité de $\beta_1$

Pour tester si la pente est significativement différente de zéro :

**Hypothèses :**
- $H_0$ : $\beta_1 = 0$ (pas de relation linéaire)
- $H_1$ : $\beta_1 \neq 0$ (relation linéaire significative)

**Statistique de test :**

$$t = \frac{\hat{\beta}_1}{SE(\hat{\beta}_1)}$$

Cette statistique suit une loi de Student à $(n-2)$ degrés de liberté.

**Règle de décision :**
- Si $|t| > t_{critique}$ ou si $p\text{-value} < \alpha$ → On rejette $H_0$
- Le coefficient est statistiquement significatif

#### Intervalle de Confiance pour $\beta_1$

$$IC_{1-\alpha}(\beta_1) = \hat{\beta}_1 \pm t_{\alpha/2, n-2} \times SE(\hat{\beta}_1)$$

---

## Application à notre exemple : Données Prostate

### 📁 Description du Jeu de Données

Notre jeu de données `prostate.txt` contient **81 observations** de patients atteints de cancer de la prostate, avec les variables suivantes :

| Variable | Description | Transformation |
|----------|-------------|----------------|
| `vol` | Volume tumoral (cm³) | `lvol` = log(vol) |
| `wht` | Poids de la prostate (g) | `lwht` = log(wht) |
| `age` | Âge du patient (années) | `lage` = log(age) |
| `bh` | Hyperplasie bénigne (cm²) | `lbh` = log(bh) |
| `pc` | Pénétration capsulaire (cm) | `lpc` = log(pc) |
| `psa` | Antigène prostatique spécifique (mg/ml) | `lpsa` = log(psa) |

### 🎯 Objectif

Prédire le niveau de **PSA** (antigène prostatique spécifique) - un marqueur important du cancer de la prostate - à partir des autres variables cliniques.

> **Note** : On utilise les transformations logarithmiques des variables pour linéariser les relations et stabiliser les variances.

### 📊 Étape 1 : Analyse des Corrélations

Avant de construire le modèle, on calcule les **coefficients de corrélation de Pearson** entre `lpsa` et chaque variable prédictive :

```
Variable    | Corrélation avec lpsa | p-value
------------|----------------------|----------
lvol        |  ~0.73               | < 0.001
lwht        |  ~0.35               | < 0.01
lpc         |  ~0.55               | < 0.001
lbh         |  ~0.17               | > 0.05
lage        |  ~0.17               | > 0.05
```

**Résultat** : La variable **`lvol`** (log du volume tumoral) présente la **corrélation la plus forte** avec `lpsa`.

### 📈 Étape 2 : Construction du Modèle

On construit une régression linéaire simple :

$$\text{lpsa} = \beta_0 + \beta_1 \times \text{lvol} + \epsilon$$

#### Estimation des coefficients (exemple de résultats typiques)

| Coefficient | Valeur estimée | Interprétation |
|-------------|----------------|----------------|
| $\hat{\beta}_0$ | ~1.5 | Valeur de lpsa quand lvol = 0 |
| $\hat{\beta}_1$ | ~0.7 | Augmentation de lpsa pour 1 unité de lvol |

#### Équation du modèle ajusté

$$\widehat{\text{lpsa}} = 1.5 + 0.7 \times \text{lvol}$$

### 📐 Étape 3 : Calculs Détaillés

#### Calcul de $\beta_1$ pas à pas

1. **Calculer les moyennes** : $\bar{x}$ (moyenne de lvol) et $\bar{y}$ (moyenne de lpsa)

2. **Calculer la covariance** :
$$Cov(X,Y) = \frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y})$$

3. **Calculer la variance de X** :
$$Var(X) = \frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})^2$$

4. **Calculer $\beta_1$** :
$$\hat{\beta}_1 = \frac{Cov(X,Y)}{Var(X)}$$

#### Calcul de R²

1. **Valeurs prédites** : $\hat{y}_i = \hat{\beta}_0 + \hat{\beta}_1 x_i$

2. **Résidus** : $e_i = y_i - \hat{y}_i$

3. **SCR** : $\sum e_i^2$

4. **SCT** : $\sum (y_i - \bar{y})^2$

5. **R²** : $1 - \frac{SCR}{SCT}$

---

## Interprétation des Résultats

### 🔍 Interprétation de $\beta_1$

Dans notre contexte avec les données transformées en logarithme :

> *"Pour chaque augmentation d'une unité de lvol (log du volume tumoral), lpsa (log du PSA) augmente en moyenne de $\beta_1$ unités."*

**En termes des variables originales** :
- Une augmentation de 1 en log correspond à une multiplication par $e \approx 2.718$
- Donc si le volume tumoral est multiplié par ~2.7, le PSA est multiplié par $e^{\beta_1}$

### 📊 Interprétation du R²

Si $R^2 \approx 0.54$ (exemple) :

> *"Le modèle de régression linéaire simple avec lvol comme prédicteur explique environ **54%** de la variabilité totale de lpsa."*

**Cela signifie que :**
- 54% de la variation du PSA est expliquée par le volume tumoral
- 46% reste inexpliquée (due à d'autres facteurs ou au hasard)

### 🧪 Interprétation du Test de Significativité

Si la **p-value < 0.001** :

> *"La relation entre le volume tumoral et le niveau de PSA est **hautement significative**. Il y a moins de 0.1% de chances d'observer une telle relation si elle n'existait pas réellement."*

### 📏 Interprétation de l'Intervalle de Confiance

Si $IC_{95\%}(\beta_1) = [0.55, 0.85]$ :

> *"Avec une confiance de 95%, le vrai coefficient $\beta_1$ se situe entre 0.55 et 0.85. Comme cet intervalle **ne contient pas 0**, on confirme que $\beta_1$ est significativement différent de zéro."*

---

## Diagnostic du Modèle

### 🔬 Graphiques de Diagnostic

Pour valider notre modèle, on examine quatre graphiques clés :

#### 1. Nuage de Points avec Droite de Régression
- **Objectif** : Visualiser l'ajustement du modèle
- **Ce qu'on cherche** : Points proches de la droite, répartition homogène

#### 2. Résidus vs Valeurs Ajustées
- **Objectif** : Vérifier l'homoscédasticité
- **Ce qu'on cherche** : Dispersion aléatoire et constante autour de 0
- **Problème si** : Forme en entonnoir → variance non constante

```
Bon (homoscédasticité)    |    Mauvais (hétéroscédasticité)
                          |
    •  •     •            |         •
  •    •  •    •          |       • •
────────•──────────       |     • •
    •  •  •               |   • •
  •     •    •            |  ••
                          | •
```

#### 3. Q-Q Plot (Quantile-Quantile)
- **Objectif** : Vérifier la normalité des résidus
- **Ce qu'on cherche** : Points alignés sur la diagonale
- **Problème si** : Écarts systématiques aux extrémités

#### 4. Histogramme des Résidus
- **Objectif** : Visualiser la distribution des résidus
- **Ce qu'on cherche** : Distribution en cloche (normale)

### ✅ Critères de Validation

| Hypothèse | Comment vérifier | ✅ OK si... |
|-----------|------------------|-------------|
| Linéarité | Graphique 1 | Points suivent une tendance linéaire |
| Homoscédasticité | Graphique 2 | Dispersion constante |
| Normalité | Graphiques 3 & 4 | Points sur la diagonale, forme en cloche |
| Indépendance | Test de Durbin-Watson | DW proche de 2 |

---

## Limites et Extensions

### ⚠️ Limites de la Régression Linéaire Simple

1. **Une seule variable explicative** : Ne capture pas l'effet combiné de plusieurs facteurs

2. **Relations non-linéaires** : Ne peut pas modéliser des relations courbes

3. **Valeurs aberrantes** : Très sensible aux outliers qui peuvent fausser les résultats

### 🚀 Extensions Possibles

#### 1. Régression Linéaire Multiple
Inclure plusieurs variables prédictives :

$$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + ... + \beta_p X_p + \epsilon$$

> Dans notre cas : inclure lwht, lpc, lage, lbh en plus de lvol pour améliorer la prédiction.

#### 2. Régression Polynomiale
Pour les relations non-linéaires :

$$Y = \beta_0 + \beta_1 X + \beta_2 X^2 + \epsilon$$

#### 3. Régression Régularisée
Pour éviter le surapprentissage :
- **Ridge** (L2)
- **Lasso** (L1)
- **Elastic Net**

---

## 📚 Résumé

| Concept | Formule / Définition |
|---------|---------------------|
| Modèle | $Y = \beta_0 + \beta_1 X + \epsilon$ |
| Pente | $\hat{\beta}_1 = \frac{Cov(X,Y)}{Var(X)}$ |
| Intercept | $\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}$ |
| R² | $R^2 = 1 - \frac{SCR}{SCT}$ |
| Test t | $t = \frac{\hat{\beta}_1}{SE(\hat{\beta}_1)}$ |

### 🎯 Dans notre exemple Prostate

1. **Variable cible** : lpsa (log du PSA)
2. **Meilleur prédicteur** : lvol (log du volume tumoral)
3. **Relation** : Positive et significative
4. **Qualité** : R² modéré → possibilité d'amélioration avec la régression multiple

---

## 📖 Références

- *An Introduction to Statistical Learning* - Gareth James et al.
- *The Elements of Statistical Learning* - Hastie, Tibshirani, Friedman
- Stamey, T.A., et al. (1989). *Prostate specific antigen as a serum marker for adenocarcinoma of the prostate*. New England Journal of Medicine.

---

*Document rédigé dans le cadre du cours IF.1105 - Data Science à l'ISEP*
