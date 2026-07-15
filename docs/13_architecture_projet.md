# Architecture du projet

> Comprendre comment le code source est organisé et pourquoi chaque dossier possède une responsabilité spécifique.

---

# Objectif de cette organisation

L’architecture applicative présentée dans le chapitre précédent expliquait comment les grands composants communiquent entre eux.

Ce chapitre présente maintenant la **vue structurelle du projet**.

Il répond à la question suivante :

> Comment le code est-il réparti dans les dossiers et les fichiers ?

L’objectif est d’éviter une application monolithique dans laquelle l’entraînement, l’API, les simulations, le monitoring et l’interface utilisateur seraient regroupés au même endroit.

Le projet est donc organisé en modules spécialisés afin d’améliorer :

- la lisibilité ;
- la maintenance ;
- les tests ;
- la réutilisation ;
- l’évolutivité.

---

# Arborescence générale

```text
EXO_1/

├── api/
│   ├── routes_monitoring.py
│   ├── routes_prediction.py
│   └── routes_simulation.py
│
├── artefacts/
│   └── model/
│       └── best_model.zip
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── dashboard/
│   ├── assets/
│   ├── api_client.py
│   ├── dashboard_main.py
│   ├── dashboard_monitoring.py
│   └── dashboard_simulation.py
│
├── docs/
│
├── notebook/
│   └── LunarLander.ipynb
│
├── services/
│   ├── load_model.py
│   ├── monitoring_services.py
│   ├── prediction_services.py
│   ├── schemas_pydantic.py
│   └── simulation_services.py
│
├── static/
│   ├── fonts/
│   └── front/
│
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

> Cette arborescence reprend l’organisation réelle du projet. Certains noms peuvent légèrement varier selon la version finale du dépôt.

---

# Vue structurelle

```mermaid
flowchart TB

ROOT[EXO_1]

ROOT --> API[api]
ROOT --> SERVICES[services]
ROOT --> DASHBOARD[dashboard]
ROOT --> CONFIG[config]
ROOT --> ARTEFACTS[artefacts]
ROOT --> NOTEBOOK[notebook]
ROOT --> DOCS[docs]
ROOT --> STATIC[static]
ROOT --> MAIN[main.py]

API --> ROUTES[Routes FastAPI]
SERVICES --> LOGIC[Logique métier]
DASHBOARD --> UI[Interface Streamlit]
CONFIG --> SETTINGS[Configuration]
ARTEFACTS --> MODEL[Modèle entraîné]
NOTEBOOK --> TRAINING[Expérimentation et entraînement]
DOCS --> DOCUMENTATION[Documentation]
STATIC --> ASSETS[Ressources statiques]
MAIN --> APP[Point d’entrée FastAPI]
```

Cette organisation distingue clairement :

- la phase d’expérimentation ;
- la logique métier ;
- l’exposition de l’API ;
- l’interface utilisateur ;
- les ressources générées ;
- la configuration.

---

# Le dossier `notebook/`

Le dossier `notebook/` contient les expérimentations de Reinforcement Learning.

Il regroupe notamment :

- la création de l’environnement LunarLander ;
- l’entraînement de DQN ;
- l’entraînement de PPO ;
- le réglage des hyperparamètres ;
- l’évaluation des modèles ;
- la comparaison des performances ;
- la sauvegarde du meilleur modèle.

Le notebook représente donc la phase de **recherche et d’expérimentation** du projet.

---

## Pourquoi séparer le notebook de l’application ?

Le notebook est adapté à l’exploration :

- exécution cellule par cellule ;
- visualisation immédiate ;
- comparaison rapide de plusieurs essais ;
- affichage de graphiques.

En revanche, il n’est pas adapté pour servir directement une application.

Le séparer du reste permet de distinguer :

```text
Expérimentation
      │
      ▼
Entraînement
      │
      ▼
Export du modèle
      │
      ▼
Utilisation dans l’application
```

L’application finale peut ainsi fonctionner sans ouvrir ni exécuter le notebook.

---

# Le dossier `artefacts/`

Le dossier `artefacts/` contient les éléments produits par la phase d’entraînement.

Dans le projet, il contient notamment :

```text
artefacts/

└── model/

    └── best_model.zip
```

Le fichier `best_model.zip` correspond au modèle sélectionné après la comparaison entre DQN et PPO.

---

## Pourquoi utiliser un dossier d’artefacts ?

Un artefact est un fichier produit par un processus technique.

Dans ce projet, il peut s’agir de :

- modèles entraînés ;
- fichiers de métriques ;
- graphiques exportés ;
- vidéos de simulation.

La séparation des artefacts présente plusieurs avantages :

- éviter de mélanger code et fichiers générés ;
- identifier facilement la version utilisée en production ;
- réutiliser le modèle sans relancer l’entraînement ;
- faciliter le déploiement.

---

# Le dossier `services/`

Le dossier `services/` contient la logique métier de l’application.

C’est la couche qui réalise les traitements réels.

```text
services/

├── load_model.py
├── prediction_services.py
├── simulation_services.py
├── monitoring_services.py
└── schemas_pydantic.py
```

Chaque fichier possède une responsabilité spécifique.

---

# `load_model.py`

Ce module est responsable du chargement du modèle entraîné.

Son rôle est de :

- localiser le fichier `best_model.zip` ;
- charger le modèle Stable Baselines3 ;
- le rendre disponible pour les autres services ;
- éviter de recharger inutilement le modèle à chaque requête.

---

## Pourquoi charger le modèle une seule fois ?

Le chargement d’un modèle depuis le disque possède un coût.

Le recharger à chaque prédiction provoquerait :

- des temps de réponse plus longs ;
- des accès disque inutiles ;
- une consommation de ressources plus importante.

Le modèle est donc chargé au démarrage ou lors de la première utilisation, puis réutilisé.

---

# `prediction_services.py`

Le service de prédiction fait le lien entre une observation LunarLander et le modèle PPO.

Il réalise principalement les étapes suivantes :

```text
Observation reçue
        │
        ▼
Validation du format
        │
        ▼
Appel à model.predict()
        │
        ▼
Récupération de l’action
        │
        ▼
Retour du résultat
```

Il ne gère ni l’affichage ni les routes HTTP.

---

## Responsabilités

Le service est chargé :

- de recevoir les huit observations ;
- de les convertir au format attendu ;
- d’interroger le modèle ;
- de récupérer l’action prédite ;
- de retourner un résultat exploitable par l’API.

---

# `simulation_services.py`

Le service de simulation exécute un épisode complet dans Gymnasium.

Il orchestre :

- la création de l’environnement ;
- la réinitialisation avec `reset()` ;
- la prédiction d’une action ;
- l’exécution de `step()` ;
- l’accumulation des récompenses ;
- la détection de la fin de l’épisode ;
- l’enregistrement des images ;
- la génération éventuelle d’une vidéo.

---

## Flux d’une simulation

```mermaid
flowchart TD

A[Création de LunarLander] --> B[reset]
B --> C[Observation]
C --> D[Prédiction PPO]
D --> E[Action]
E --> F[env.step]
F --> G[Reward + nouvel état]
G --> H{Épisode terminé ?}

H -- Non --> C
H -- Oui --> I[Résultat final]
I --> J[Sauvegarde monitoring]
```

Ce service constitue l’orchestrateur principal d’un épisode.

---

# `monitoring_services.py`

Le service de monitoring conserve les données produites par les simulations.

Il peut notamment stocker :

- l’identifiant de l’épisode ;
- la récompense totale ;
- le nombre d’étapes ;
- le statut de réussite ;
- les observations ;
- les actions exécutées ;
- l’historique des épisodes.

---

## Pourquoi séparer le monitoring ?

Le monitoring ne doit pas alourdir le service de simulation.

Le `SimulationService` produit les données.

Le `MonitoringService` les stocke et les prépare pour leur affichage.

Cette séparation permet de faire évoluer le monitoring sans modifier la logique de simulation.

---

# `schemas_pydantic.py`

Ce module contient les schémas de données utilisés par FastAPI.

Les schémas Pydantic permettent de définir clairement :

- le format des requêtes ;
- le format des réponses ;
- le type des champs ;
- les contraintes de validation.

Par exemple, une requête de prédiction doit contenir les huit observations attendues par LunarLander.

---

## Pourquoi utiliser Pydantic ?

Pydantic apporte :

- une validation automatique ;
- des messages d’erreur explicites ;
- une documentation OpenAPI précise ;
- un contrat clair entre l’API et ses clients.

Une requête incomplète ou mal typée est rejetée avant d’être transmise au modèle.

---

# Le dossier `api/`

Le dossier `api/` contient les routes FastAPI.

```text
api/

├── routes_prediction.py
├── routes_simulation.py
└── routes_monitoring.py
```

Les routes constituent la couche HTTP de l’application.

Elles reçoivent les requêtes des clients et délèguent les traitements aux services.

---

# `routes_prediction.py`

Cette route expose la fonctionnalité de prédiction.

Elle :

- reçoit une observation ;
- la valide grâce à Pydantic ;
- appelle le `PredictionService` ;
- retourne l’action choisie.

La route ne contient pas elle-même la logique du modèle.

---

# `routes_simulation.py`

Cette route permet de lancer une simulation complète.

Elle appelle le `SimulationService`, puis retourne par exemple :

- la récompense totale ;
- le nombre d’étapes ;
- le statut de réussite ;
- l’URL de la vidéo générée.

---

# `routes_monitoring.py`

Cette route expose les données enregistrées par le `MonitoringService`.

Elle permet au Dashboard d’obtenir :

- l’historique des épisodes ;
- les résultats du dernier épisode ;
- les statistiques nécessaires aux graphiques.

---

# Pourquoi garder des routes légères ?

Une route doit principalement :

1. recevoir une requête ;
2. appeler un service ;
3. retourner une réponse.

La logique métier n’y est pas placée.

Cette approche évite les routes longues et difficiles à maintenir.

```python
@router.post("/simulation")
def run_simulation():
    return simulation_service.run_episode()
```

La route reste simple, tandis que le service prend en charge le traitement complet.

---

# Le dossier `dashboard/`

Le dossier `dashboard/` contient l’interface utilisateur développée avec Streamlit.

```text
dashboard/

├── assets/
├── api_client.py
├── dashboard_main.py
├── dashboard_simulation.py
└── dashboard_monitoring.py
```

Chaque fichier correspond à une partie de l’interface.

---

# `dashboard_main.py`

Ce fichier constitue le point d’entrée du Dashboard.

Il est responsable notamment :

- de la configuration générale de la page ;
- du chargement du style ;
- de l’organisation des onglets ;
- de l’appel des modules de simulation et de monitoring.

Il ne réalise aucune prédiction directement.

---

# `dashboard_simulation.py`

Ce module contient l’interface liée aux simulations.

Il permet à l’utilisateur :

- de lancer une simulation ;
- de voir la récompense obtenue ;
- d’afficher le nombre d’étapes ;
- de consulter la vidéo générée.

---

# `dashboard_monitoring.py`

Ce module affiche les informations de monitoring.

Il peut présenter :

- l’historique des récompenses ;
- la distribution des actions ;
- la réussite des épisodes ;
- les observations ;
- les graphiques de suivi.

---

# `api_client.py`

Le fichier `api_client.py` centralise les appels HTTP adressés à FastAPI.

Il évite d’écrire directement des requêtes dans chaque page Streamlit.

```text
Dashboard Simulation
          │
          ▼
      APIClient
          │
          ▼
        FastAPI
```

---

## Pourquoi centraliser les appels API ?

Cette organisation évite la duplication.

Sans client dédié, plusieurs fichiers contiendraient les mêmes instructions :

```python
requests.get(...)
requests.post(...)
response.raise_for_status()
```

Avec `APIClient`, la gestion des requêtes et des erreurs est regroupée dans un seul module.

---

# Le dossier `config/`

Le dossier `config/` contient les paramètres globaux de l’application.

Par exemple :

- titre de l’API ;
- description ;
- version ;
- chemins vers les modèles ;
- URLs de services ;
- constantes applicatives.

---

## Pourquoi centraliser la configuration ?

Sans module de configuration, les mêmes valeurs seraient répétées dans plusieurs fichiers.

Cela entraînerait un risque d’incohérence.

Avec une configuration centralisée, une modification est effectuée une seule fois.

---

# Le dossier `static/`

Le dossier `static/` contient les ressources servies directement par FastAPI.

Il peut contenir :

- les polices ;
- les images ;
- les vidéos générées ;
- certains fichiers du front.

Dans ton projet, ce dossier permet notamment d’exposer les vidéos de simulation et la police utilisée dans le Dashboard.

---

## Pourquoi utiliser des fichiers statiques ?

Une vidéo générée par le serveur doit pouvoir être consultée par le Dashboard.

FastAPI monte donc le dossier avec `StaticFiles`.

Exemple :

```python
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)
```

Le Dashboard peut ensuite accéder au fichier grâce à une URL HTTP.

---

# Le dossier `docs/`

Le dossier `docs/` contient la documentation technique du projet.

Il regroupe notamment :

- le manuel de soutenance ;
- les explications sur DQN et PPO ;
- l’architecture ;
- les hyperparamètres ;
- les résultats ;
- les questions du jury.

Cette documentation peut être publiée avec MkDocs.

---

# Le fichier `main.py`

Le fichier `main.py` constitue le point d’entrée de l’API FastAPI.

Il est chargé de :

- créer l’objet `FastAPI` ;
- renseigner les métadonnées ;
- monter le dossier statique ;
- enregistrer les différents routeurs.

Exemple simplifié :

```python
app = FastAPI(
    title=API_TITLE,
    description=API_DESCRIPTION,
    version=API_VERSION
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

app.include_router(prediction_router)
app.include_router(simulation_router)
app.include_router(monitoring_router)
```

---

## Pourquoi ne pas placer la logique métier dans `main.py` ?

Le fichier principal doit rester léger.

Son rôle est de construire l’application, pas d’exécuter des simulations ou des prédictions.

Cette approche rend le point d’entrée immédiatement compréhensible.

---

# Les fichiers de gestion du projet

## `pyproject.toml`

Ce fichier décrit notamment :

- les dépendances Python ;
- les métadonnées du projet ;
- la version de Python ;
- les outils de développement.

Il permet de recréer l’environnement de manière reproductible.

---

## `uv.lock`

Le fichier de verrouillage conserve les versions exactes des dépendances.

Il garantit que tous les environnements utilisent les mêmes versions des bibliothèques.

---

## `README.md`

Le README présente le projet et explique généralement :

- son objectif ;
- l’installation ;
- les commandes de lancement ;
- l’organisation générale ;
- les principales fonctionnalités.

Il constitue le premier point d’entrée pour un nouveau développeur.

---

# Principes d’architecture appliqués

## Séparation des responsabilités

Chaque module possède un rôle précis.

| Module | Responsabilité |
|---|---|
| `api/` | Exposer les routes HTTP |
| `services/` | Exécuter la logique métier |
| `dashboard/` | Afficher l’interface utilisateur |
| `config/` | Centraliser les paramètres |
| `artefacts/` | Stocker les fichiers générés |
| `notebook/` | Expérimenter et entraîner |
| `static/` | Exposer les ressources statiques |
| `docs/` | Documenter le projet |

---

## Faible couplage

Les composants dépendent le moins possible les uns des autres.

Le Dashboard ne connaît pas l’implémentation interne du modèle.

Il connaît seulement l’API.

Les routes ne connaissent pas les détails de Stable Baselines3.

Elles connaissent seulement les services.

---

## Forte cohésion

Chaque module regroupe des fonctionnalités proches.

Par exemple, toutes les fonctions liées à la simulation sont réunies dans le `SimulationService`.

---

## Réutilisabilité

Les services peuvent être appelés :

- depuis l’API ;
- depuis des tests ;
- depuis un script Python ;
- depuis une autre interface.

---

## Testabilité

La logique métier étant séparée des routes et de l’interface, elle peut être testée indépendamment.

Par exemple :

- tester une prédiction sans lancer Streamlit ;
- tester le monitoring sans effectuer de requête HTTP ;
- tester une simulation sans afficher le Dashboard.

---

# Différence avec l’architecture applicative

Il est important de distinguer les deux vues.

## Architecture applicative

Elle décrit les échanges entre les composants.

```text
Utilisateur
    ↓
Streamlit
    ↓
FastAPI
    ↓
Services
    ↓
Modèle et environnement
```

## Architecture du projet

Elle décrit l’organisation physique du code.

```text
api/
services/
dashboard/
config/
artefacts/
notebook/
```

Ces deux architectures sont complémentaires.

---

# Avantages de l’organisation retenue

## Lisibilité

Un nouveau développeur identifie rapidement où se trouve chaque fonctionnalité.

## Maintenance

Une modification reste généralement limitée à un module.

## Évolutivité

Il est possible d’ajouter :

- un nouvel algorithme ;
- une nouvelle route ;
- une nouvelle page Streamlit ;
- un stockage persistant pour le monitoring.

## Déploiement

Le modèle entraîné et l’application sont séparés du notebook.

## Reproductibilité

Les dépendances et les artefacts sont clairement identifiés.

---

# Limites actuelles

L’architecture est adaptée à une démonstration locale, mais certaines limites doivent être reconnues.

- Le monitoring est principalement conservé en mémoire.
- Le modèle est chargé localement.
- L’API et le Dashboard sont exécutés sur la même machine.
- Aucun système d’authentification n’est prévu.
- Le projet ne dispose pas encore d’un stockage persistant pour l’historique.

Ces choix restent cohérents avec le périmètre pédagogique du projet.

---

# Évolutions possibles

Plusieurs améliorations pourraient être ajoutées :

- base PostgreSQL pour le monitoring ;
- Dockerisation de FastAPI et Streamlit ;
- tests unitaires automatisés ;
- journalisation centralisée ;
- gestion de plusieurs versions de modèles ;
- configuration par variables d’environnement ;
- authentification de l’API ;
- déploiement cloud.

---

# À retenir

!!! success "Points clés"

    - Le projet est organisé en dossiers spécialisés.
    - Le notebook sert à l’expérimentation et n’est pas utilisé directement par l’application.
    - Les artefacts contiennent le modèle entraîné.
    - Les routes FastAPI délèguent la logique aux services.
    - Le Dashboard communique avec l’API via un client dédié.
    - La configuration et les ressources statiques sont centralisées.
    - Cette organisation améliore la lisibilité, la maintenance, les tests et l’évolutivité.

---

# Questions du jury

??? question "Quelle est la différence entre l’architecture de l’application et l’architecture du projet ?"

    L’architecture de l’application décrit les échanges entre Streamlit, FastAPI, les services, le modèle et Gymnasium. L’architecture du projet décrit l’organisation physique du code dans les dossiers et les fichiers.

---

??? question "Pourquoi séparer les routes et les services ?"

    Les routes gèrent uniquement la communication HTTP. Les services contiennent la logique métier. Cette séparation rend le code plus lisible, réutilisable et plus facile à tester.

---

??? question "Pourquoi le Dashboard ne charge-t-il pas directement le modèle ?"

    Le Dashboard doit uniquement gérer l’affichage et les interactions utilisateur. Le passage par FastAPI garantit une séparation claire entre l’interface et l’intelligence artificielle.

---

??? question "Pourquoi conserver les notebooks dans un dossier séparé ?"

    Les notebooks sont utilisés pour les expérimentations et l’entraînement. L’application finale ne doit pas dépendre de cellules interactives. Le modèle est exporté puis consommé par les services.

---

??? question "Pourquoi utiliser un dossier artefacts ?"

    Il centralise les fichiers produits par l’entraînement, notamment le meilleur modèle. Cela évite de mélanger les fichiers générés avec le code source et facilite leur réutilisation.

---

??? question "Quels sont les avantages de cette architecture ?"

    Elle améliore la modularité, la lisibilité, la maintenance, la testabilité et l’évolutivité. Chaque composant peut être modifié sans remettre en cause toute l’application.

---

??? question "Cette architecture est-elle prête pour la production ?"

    Elle constitue une base propre et modulaire, mais un déploiement en production nécessiterait notamment une base persistante, une authentification, des tests automatisés, une journalisation renforcée et une conteneurisation.

---

# Conclusion

L’architecture du projet complète l’architecture applicative.

La première explique comment les composants communiquent.

La seconde montre comment le code est réellement organisé.

Le projet repose sur une séparation claire entre :

- l’expérimentation ;
- les artefacts du modèle ;
- la logique métier ;
- les routes HTTP ;
- l’interface utilisateur ;
- la documentation.

Cette structure rend le projet plus compréhensible, plus maintenable et plus facile à faire évoluer.