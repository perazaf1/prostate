# Prostate Dataset Analysis - Structure du Projet

## 📁 Architecture du Projet

Le code a été factorisé en modules pour améliorer la lisibilité et la maintenabilité.

```
Prostate/
├── app.py                          # Application principale (135 lignes)
├── app_backup.py                   # Backup de l'ancien fichier monolithique
├── prostate.txt                    # Données
├── CLAUDE.md                       # Instructions pour Claude Code
├── README_STRUCTURE.md             # Ce fichier
│
├── config/                         # Configuration et constantes
│   ├── __init__.py
│   └── constants.py                # Couleurs, styles, textes longs
│
├── utils/                          # Fonctions utilitaires
│   ├── __init__.py
│   ├── data_loader.py             # Chargement et transformation des données
│   └── plotting.py                # Fonctions de style des graphiques
│
└── sections/                       # Sections de l'application
    ├── __init__.py
    ├── overview.py                # Vue d'ensemble et contexte médical
    ├── data_exploration.py        # Statistiques descriptives et visualisations
    ├── pca_analysis.py            # Analyse PCA complète
    ├── linear_regression.py       # Régression linéaire (à implémenter)
    ├── confidence_intervals.py    # Intervalles de confiance (à implémenter)
    └── conclusion.py              # Conclusions finales (à implémenter)
```

## 🎯 Avantages de cette Structure

### 1. **Lisibilité**
- `app.py` réduit de **837 → 135 lignes** (-84%)
- Chaque section dans son propre fichier (~150-400 lignes)
- Code organisé par responsabilité

### 2. **Maintenabilité**
- Modifications isolées (une section = un fichier)
- Facile à déboguer (erreur localisée)
- Pas de scroll infini

### 3. **Réutilisabilité**
- Fonctions utilitaires partagées (`utils/`)
- Constantes centralisées (`config/`)
- Sections indépendantes

### 4. **Travail en Équipe**
- Chacun peut travailler sur une section différente
- Moins de conflits Git
- Revues de code plus simples

## 🚀 Utilisation

### Lancer l'application

```bash
python -m streamlit run app.py
```

### Ajouter une nouvelle section

1. Créer un fichier dans `sections/` (ex: `new_section.py`)
2. Définir une fonction `render_new_section(prostate)`
3. Importer dans `app.py`:
   ```python
   from sections.new_section import render_new_section
   ```
4. Ajouter dans le menu de navigation
5. Ajouter le rendu conditionnel:
   ```python
   elif section == "🆕 New Section":
       render_new_section(prostate)
   ```

### Modifier les constantes

Éditer `config/constants.py` pour changer:
- Couleurs (`COLORS`)
- Style des graphiques (`PLOT_STYLE`)
- Textes longs (interprétations, conclusions)
- Listes de variables

## 📝 Fichiers Principaux

### `app.py` (Application principale)
- Configuration Streamlit
- CSS personnalisé
- Navigation sidebar
- Routing vers les sections

### `config/constants.py`
- Palette de couleurs
- Configuration des graphiques
- Textes et interprétations
- Définitions des variables

### `utils/data_loader.py`
- `load_data()`: Charge le dataset avec cache
- `add_log_transformations()`: Ajoute les transformations logarithmiques

### `utils/plotting.py`
- `style_plot()`: Style unifié pour les graphiques
- `format_interpretation()`: Formatage des interprétations

### Sections
Chaque section expose une fonction `render_xxx(prostate)`:
- **overview.py**: Contexte médical, objectifs, aperçu des données
- **data_exploration.py**: Histogrammes, boxplots, scatter plots, corrélations
- **pca_analysis.py**: Analyse de variance, standardisation, PCA complète avec loadings et biplot

## 🔧 Dépendances

```python
streamlit
pandas
numpy
matplotlib
seaborn
scikit-learn
```

## 💡 Bonnes Pratiques

1. **Imports**: Toujours importer depuis les modules
   ```python
   from config.constants import COLORS
   from utils.plotting import style_plot
   ```

2. **Fonctions de rendu**: Prennent le DataFrame en paramètre
   ```python
   def render_section(prostate):
       # Votre code ici
   ```

3. **Constantes**: Utiliser celles de `config/constants.py`
   - Ne pas hard-coder les couleurs
   - Ne pas dupliquer les listes de variables

4. **Cache**: Les données sont automatiquement cachées via `@st.cache_data`

## 🐛 Dépannage

### Erreur d'import
```
ModuleNotFoundError: No module named 'config'
```
**Solution**: Exécuter depuis le dossier `Prostate/`

### Données non trouvées
```
FileNotFoundError: prostate.txt
```
**Solution**: Le fichier cherche d'abord `./prostate.txt`, puis le chemin absolu

### Graphique ne s'affiche pas
**Solution**: Vérifier les imports matplotlib et l'appel à `st.pyplot(fig)`

## 📊 Prochaines Étapes

Les sections suivantes sont à implémenter:
- [ ] Linear regression (`sections/linear_regression.py`)
- [ ] Confidence intervals (`sections/confidence_intervals.py`)
- [ ] Conclusion (`sections/conclusion.py`)

Des stubs ont été créés pour ces sections. Vous pouvez copier la structure de `pca_analysis.py` comme modèle.

## 👥 Contributeurs

Paul-Emile, Ghasper, Adrien

---

*Structure créée le 2026-01-22 pour améliorer la maintenabilité du code.*
