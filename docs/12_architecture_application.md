# Architecture de l'application

> Comprendre comment les différents composants de l'application collaborent pour permettre l'utilisation du modèle de Reinforcement Learning.

---

# Pourquoi développer une application ?

L'entraînement d'un modèle de Reinforcement Learning constitue une première étape.

Pour qu'il puisse être utilisé facilement, il est nécessaire de construire une application permettant de :

- charger automatiquement le modèle entraîné ;
- lancer des simulations ;
- effectuer des prédictions ;
- suivre les performances ;
- proposer une interface utilisateur simple.

L'objectif est donc de transformer un modèle de Reinforcement Learning en une application exploitable.

---

# Vue d'ensemble

L'application est composée de plusieurs composants ayant chacun une responsabilité bien définie.

```mermaid
flowchart LR

U[Utilisateur]

U --> D[Dashboard Streamlit]

D --> A[FastAPI]

A --> P[Prediction Service]

A --> S[Simulation Service]

A --> M[Monitoring Service]

P --> MODEL[Modèle PPO]

S --> MODEL

S --> G[Gymnasium]

M --> DATA[Données de monitoring]
```

Chaque composant possède une responsabilité unique.

Cette séparation facilite la maintenance et l'évolution du projet.

---

# Fonctionnement général

Le fonctionnement de l'application suit toujours le même enchaînement.

```text
Utilisateur

↓

Dashboard Streamlit

↓

FastAPI

↓

Service concerné

↓

Modèle PPO ou Gymnasium

↓

Résultat

↓

Dashboard
```

L'utilisateur ne communique jamais directement avec le modèle.

Toutes les requêtes transitent par l'API.

---

# Le Dashboard Streamlit

Le Dashboard constitue le point d'entrée de l'application.

Il permet notamment de :

- lancer une simulation ;
- afficher les résultats ;
- consulter les statistiques ;
- visualiser les vidéos générées.

Le Dashboard ne réalise aucun calcul lié au Reinforcement Learning.

Son rôle est uniquement d'interagir avec l'utilisateur.

---

# Pourquoi Streamlit ?

Streamlit permet de développer rapidement une interface graphique en Python.

Ses principaux avantages sont :

- simplicité ;
- rapidité de développement ;
- excellente intégration avec Python ;
- affichage dynamique des résultats.

Il est particulièrement adapté aux projets de Machine Learning.

---

# FastAPI

FastAPI constitue le cœur de communication de l'application.

Toutes les demandes provenant du Dashboard transitent par l'API.

FastAPI reçoit les requêtes, appelle le service approprié puis renvoie une réponse au Dashboard.

---

# Pourquoi utiliser une API ?

Une API présente plusieurs avantages.

Elle permet de séparer :

- l'interface utilisateur ;
- la logique métier ;
- le modèle d'intelligence artificielle.

Le modèle devient ainsi totalement indépendant de l'interface.

Il peut être utilisé par :

- Streamlit ;
- une application web ;
- une application mobile ;
- un autre programme Python.

---

# Les services

Toute la logique métier est regroupée dans des services spécialisés.

Chaque service possède une responsabilité unique.

Cette architecture applique le principe de séparation des responsabilités.

---

## Prediction Service

Le Prediction Service est chargé de réaliser les prédictions.

Son fonctionnement est le suivant :

```text
Observation

↓

Chargement du modèle PPO

↓

model.predict()

↓

Action
```

Il constitue l'interface entre FastAPI et le modèle de Reinforcement Learning.

---

## Simulation Service

Le Simulation Service pilote l'environnement Gymnasium.

Il est responsable de :

- créer l'environnement ;
- exécuter un épisode complet ;
- calculer la récompense totale ;
- récupérer les observations ;
- générer les vidéos.

Il est le seul composant qui dialogue directement avec Gymnasium.

---

## Monitoring Service

Le Monitoring Service centralise les informations produites durant les simulations.

Il conserve notamment :

- la récompense totale ;
- le nombre d'étapes ;
- le succès de l'atterrissage ;
- l'historique des simulations.

Ces informations sont ensuite affichées dans le Dashboard.

---

# Communication entre les composants

Toutes les communications suivent le même principe.

```mermaid
sequenceDiagram

participant U as Utilisateur

participant D as Dashboard

participant A as FastAPI

participant S as Service

participant M as Modèle PPO

participant G as Gymnasium

U->>D: Lance une action

D->>A: Requête HTTP

A->>S: Appel du service

alt Prédiction
    S->>M: predict()
    M-->>S: Action
else Simulation
    S->>G: step()
    G-->>S: Observation + Reward
end

S-->>A: Résultat

A-->>D: Réponse JSON

D-->>U: Affichage
```

Cette architecture permet de remplacer facilement un composant sans modifier les autres.

---

# Pourquoi utiliser des services ?

Les services permettent de centraliser toute la logique métier.

Cette approche présente plusieurs avantages.

## Lisibilité

Chaque service traite un seul domaine fonctionnel.

---

## Maintenance

Une modification du Prediction Service n'a aucun impact sur le Dashboard.

---

## Réutilisation

Les mêmes services peuvent être utilisés :

- par l'API ;
- par un script Python ;
- par des tests unitaires.

---

## Évolutivité

Si le modèle PPO est remplacé demain par SAC ou A2C, seul le Prediction Service devra être adapté.

Le reste de l'application restera inchangé.

---

# Les avantages de cette architecture

Cette architecture présente plusieurs bénéfices.

## Modularité

Chaque composant possède une responsabilité clairement définie.

---

## Faible couplage

Les différents composants communiquent via des interfaces bien définies.

Ils restent donc indépendants les uns des autres.

---

## Évolutivité

Il devient facile :

- d'ajouter un nouvel algorithme ;
- de développer un nouveau Dashboard ;
- de créer une nouvelle route API.

---

## Réutilisabilité

Le modèle entraîné peut être utilisé par plusieurs applications différentes sans modification.

---

# À retenir

!!! success "Points clés"

    - L'application est organisée autour de composants indépendants.
    - Le Dashboard constitue l'interface utilisateur.
    - FastAPI joue le rôle d'intermédiaire entre les clients et les services.
    - Les services regroupent toute la logique métier.
    - Le modèle PPO est complètement indépendant de l'interface utilisateur.
    - Cette architecture facilite la maintenance, les tests et les évolutions futures.

---

# Questions du jury

??? question "Pourquoi avoir développé une API ?"

    L'API permet de séparer le modèle d'intelligence artificielle de son interface utilisateur. Le modèle peut ainsi être utilisé par différents clients sans être modifié.

---

??? question "Pourquoi utiliser des services ?"

    Les services regroupent la logique métier. Cette organisation améliore la lisibilité du code, facilite les tests et limite les dépendances entre les différents composants.

---

??? question "Pourquoi Streamlit communique-t-il avec FastAPI plutôt qu'avec le modèle ?"

    Cette architecture respecte le principe de séparation des responsabilités. Le Dashboard se contente d'afficher les résultats tandis que FastAPI centralise les traitements et les appels au modèle.

---

## Conclusion

L'architecture de l'application repose sur une séparation claire entre l'interface utilisateur, les services métier, l'API et le modèle de Reinforcement Learning.

Cette organisation rend l'application plus robuste, plus maintenable et plus évolutive. Elle permet également de réutiliser facilement le modèle dans d'autres contextes sans modifier son implémentation.