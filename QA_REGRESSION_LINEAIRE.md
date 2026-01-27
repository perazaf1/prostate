# Questions & Réponses - Régression Linéaire

## 📊 1. Le Coefficient de Détermination R²

### Q1: Qu'est-ce que le R² et comment l'interpréter ?

**Réponse:**
Le R² (coefficient de détermination) mesure la **proportion de la variance de Y expliquée par le modèle**.
- R² = 1 - (SS_res / SS_tot)
- **R² = 0** : Le modèle n'explique rien de la variabilité de Y
- **R² = 1** : Le modèle explique parfaitement Y
- **R² = 0.75** : 75% de la variance de Y est expliquée par les variables X

### Q2: Pourquoi le R² augmente-t-il toujours quand on ajoute une variable ?

**Réponse:**
Le R² **ne peut jamais diminuer** en ajoutant une variable car :
- Chaque variable supplémentaire capture au moins une infime partie de la variance résiduelle
- Même une variable aléatoire peut "par hasard" expliquer une petite partie de la variance
- C'est un problème de **sur-ajustement (overfitting)**

→ **Solution** : Utiliser le **R² ajusté** qui pénalise l'ajout de variables non significatives.

### Q3: Quelle est la formule du R² ajusté et pourquoi l'utiliser ?

**Réponse:**
```
R²_ajusté = 1 - [(1 - R²) × (n - 1) / (n - p - 1)]
```
Où :
- n = nombre d'observations
- p = nombre de variables explicatives

**Avantages** :
- Pénalise l'ajout de variables inutiles
- Peut **diminuer** si une variable n'apporte pas assez d'information
- Plus fiable pour comparer des modèles avec différents nombres de variables

---

## 📈 2. Transformations Logarithmiques

### Q4: Pourquoi appliquer une transformation log sur une variable ?

**Réponse:**
On applique log() pour :
1. **Linéariser une relation non-linéaire** (exponentielle → linéaire)
2. **Réduire l'hétéroscédasticité** (variance non constante des résidus)
3. **Normaliser une distribution asymétrique** (skewed)
4. **Stabiliser la variance** quand elle augmente avec Y
5. **Interpréter en termes de pourcentages** (élasticités)

### Q5: Comment interpréter les coefficients avec log ?

**Réponse:**

| Modèle | Équation | Interprétation de β |
|--------|----------|---------------------|
| **Lin-Lin** | Y = α + βX | ↑X de 1 unité → ↑Y de β unités |
| **Log-Lin** | log(Y) = α + βX | ↑X de 1 unité → ↑Y de β×100 % |
| **Lin-Log** | Y = α + β×log(X) | ↑X de 1% → ↑Y de β/100 unités |
| **Log-Log** | log(Y) = α + β×log(X) | ↑X de 1% → ↑Y de β % (élasticité) |

### Q6: Quand ne pas utiliser log ?

**Réponse:**
- Quand les données contiennent des **valeurs ≤ 0** (log non défini)
- Quand la relation est déjà **linéaire**
- Quand l'interprétation en **pourcentage** n'a pas de sens

---

## 🔍 3. Hypothèses de la Régression Linéaire

### Q7: Quelles sont les 4 hypothèses fondamentales de la régression linéaire ?

**Réponse:**
1. **Linéarité** : La relation entre X et Y est linéaire
2. **Homoscédasticité** : La variance des résidus est constante
3. **Normalité des résidus** : Les résidus suivent une loi normale
4. **Indépendance** : Les résidus sont indépendants entre eux

### Q8: Comment vérifier ces hypothèses ?

**Réponse:**
| Hypothèse | Vérification graphique | Test statistique |
|-----------|------------------------|------------------|
| Linéarité | Scatter plot, Résidus vs Fitted | Test RESET |
| Homoscédasticité | Résidus vs Fitted | Test de Breusch-Pagan |
| Normalité | QQ-plot, Histogramme | Test de Shapiro-Wilk |
| Indépendance | Plot des résidus | Test de Durbin-Watson |

---

## 📉 4. Analyse des Résidus

### Q9: Qu'est-ce qu'un résidu et pourquoi l'analyser ?

**Réponse:**
Le résidu = **valeur observée - valeur prédite** : εᵢ = Yᵢ - Ŷᵢ

**Pourquoi les analyser ?**
- Détecter les **outliers** (valeurs aberrantes)
- Vérifier les **hypothèses** du modèle
- Identifier des **patterns non capturés** par le modèle
- Améliorer le modèle si nécessaire

### Q10: Que signifie une forme de "cône" dans le graphe des résidus ?

**Réponse:**
Une forme de **cône (funnel)** indique une **hétéroscédasticité** :
- La variance des résidus augmente avec Y
- Le modèle est moins précis pour les grandes valeurs
- **Solution** : Transformation log(Y) ou régression pondérée

---

## 🎯 5. Sélection de Variables

### Q11: Quels critères utiliser pour sélectionner les variables ?

**Réponse:**
| Critère | Description | Objectif |
|---------|-------------|----------|
| **R² ajusté** | Pénalise le nombre de variables | Maximiser |
| **AIC** | Akaike Information Criterion | Minimiser |
| **BIC** | Bayesian Information Criterion | Minimiser |
| **p-value** | Significativité statistique | < 0.05 |

### Q12: Quelle est la différence entre AIC et BIC ?

**Réponse:**
- **AIC = 2k - 2ln(L)** : Pénalise moins le nombre de paramètres
- **BIC = k×ln(n) - 2ln(L)** : Pénalise plus fortement (préfère les modèles simples)

Où k = nombre de paramètres, n = taille de l'échantillon, L = vraisemblance

→ **BIC** favorise des modèles plus **parcimonieux** (simples)

---

## 📊 6. Multicolinéarité

### Q13: Qu'est-ce que la multicolinéarité et pourquoi est-ce problématique ?

**Réponse:**
La **multicolinéarité** = forte corrélation entre variables explicatives.

**Problèmes** :
- Les coefficients deviennent **instables**
- Les **erreurs standard** augmentent
- Difficile d'**interpréter** l'effet individuel de chaque variable
- Les **p-values** sont faussées

### Q14: Comment détecter et traiter la multicolinéarité ?

**Réponse:**
**Détection** :
- **VIF (Variance Inflation Factor)** : VIF > 5 ou 10 = problème
- **Matrice de corrélation** : |r| > 0.8 entre variables

**Solutions** :
1. Supprimer une des variables corrélées
2. Combiner les variables (moyenne, PCA)
3. Utiliser la régression **Ridge** ou **Lasso**

---

## 🧮 7. Tests Statistiques

### Q15: Que teste le test F global ?

**Réponse:**
Le test F teste si **au moins une variable** a un effet significatif sur Y.

- **H₀** : β₁ = β₂ = ... = βₚ = 0 (aucune variable utile)
- **H₁** : Au moins un βᵢ ≠ 0

Si **p-value < 0.05** → Le modèle est globalement significatif

### Q16: Que teste le test t individuel ?

**Réponse:**
Le test t teste si **une variable spécifique** a un effet significatif.

- **H₀** : βᵢ = 0 (pas d'effet)
- **H₁** : βᵢ ≠ 0 (effet significatif)

**Attention** : En présence de multicolinéarité, une variable peut être non significative individuellement mais utile collectivement.

---

## 📈 8. Prédiction

### Q17: Quelle différence entre intervalle de confiance et intervalle de prédiction ?

**Réponse:**
| Type | Ce qu'il prédit | Largeur |
|------|-----------------|---------|
| **Intervalle de confiance** | La **moyenne** de Y pour X donné | Plus étroit |
| **Intervalle de prédiction** | Une **nouvelle observation** de Y | Plus large |

L'intervalle de prédiction est plus large car il inclut l'incertitude sur la moyenne **ET** la variabilité individuelle.

### Q18: Pourquoi l'intervalle de prédiction s'élargit-il loin de la moyenne de X ?

**Réponse:**
Plus on s'éloigne de **X̄** (moyenne des X) :
- Plus l'**incertitude** sur la pente se propage
- Plus on **extrapole** au-delà des données observées
- Moins la prédiction est **fiable**

→ C'est le phénomène du "nœud papillon" sur les graphiques de prédiction.

---

## 🎓 9. Questions de Synthèse

### Q19: Un R² de 0.95 signifie-t-il que le modèle est bon ?

**Réponse:**
**Pas nécessairement !** Un R² élevé peut indiquer :
- ✅ Un bon modèle qui capture bien la relation
- ❌ Du **sur-ajustement** (trop de variables)
- ❌ Des **données corrélées artificiellement** (ex: Y et X mesurent la même chose)

→ Toujours vérifier les **résidus** et utiliser le **R² ajusté**

### Q20: Peut-on utiliser la régression linéaire pour prouver une causalité ?

**Réponse:**
**Non !** La régression montre une **corrélation**, pas une **causalité**.

Pour établir une causalité, il faut :
1. Une **théorie** expliquant le mécanisme
2. Un **design expérimental** contrôlé
3. Exclure les **variables confondantes**
4. Vérifier la **temporalité** (la cause précède l'effet)

> "Correlation does not imply causation"

---

## 📝 Résumé des Formules Clés

| Concept | Formule |
|---------|---------|
| Régression simple | Ŷ = β₀ + β₁X |
| R² | 1 - SS_res/SS_tot |
| R² ajusté | 1 - [(1-R²)(n-1)/(n-p-1)] |
| VIF | 1/(1-R²ⱼ) |
| Résidu | εᵢ = Yᵢ - Ŷᵢ |
| MSE | Σεᵢ²/n |
| RMSE | √MSE |
