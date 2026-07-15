# Manuel de Soutenance
## Projet Reinforcement Learning
### Comparaison des algorithmes DQN et PPO sur LunarLander-v3

> **Objectif**
>
> Ce manuel a pour but d'expliquer les choix techniques réalisés durant le projet de Reinforcement Learning.
>
> Il ne s'agit pas d'un cours théorique mais d'un document permettant de comprendre, justifier et défendre les décisions prises lors de la réalisation du projet.

---

# Table des matières

## Partie I - Présentation générale

1. Présentation du projet
2. L'environnement LunarLander
3. Les bases du Reinforcement Learning

---

## Partie II - Choix technologiques

4. Gymnasium
5. Stable Baselines3
6. PyTorch

---

## Partie III - Les algorithmes

7. Deep Q-Network (DQN)
8. Proximal Policy Optimization (PPO)
9. Comparaison DQN / PPO

---

## Partie IV - Expérimentation

10. Hyperparamètres
11. Analyse des résultats
12. Évaluation

---

## Partie V - Déploiement

13. API FastAPI
14. Dashboard Streamlit

---

## Partie VI - Préparation de la soutenance

15. Questions fréquentes du jury

---

# 1. Présentation du projet

## Contexte

Le Reinforcement Learning (RL) est une branche du Machine Learning dans laquelle un agent apprend à prendre des décisions en interagissant avec un environnement.

Contrairement à un modèle supervisé, l'agent ne dispose d'aucun exemple indiquant quelle est la bonne action à effectuer.

Il apprend progressivement grâce aux récompenses reçues après chacune de ses actions.

L'objectif est donc d'apprendre une **politique de décision** (*policy*) maximisant la récompense cumulée.

---

## Objectif du projet

Le projet consiste à entraîner un agent capable de piloter automatiquement un module lunaire dans l'environnement **LunarLander-v3**.

Pour cela, deux algorithmes majeurs du Reinforcement Learning ont été comparés :

- **Deep Q-Network (DQN)**, représentant les méthodes *Value-Based* ;
- **Proximal Policy Optimization (PPO)**, représentant les méthodes *Policy-Based*.

L'objectif n'était pas uniquement d'entraîner un agent performant, mais également de comprendre les différences entre ces deux approches et d'identifier celle offrant les meilleurs résultats sur cet environnement.

---

## Pourquoi ce projet ?

Ce projet permet d'aborder plusieurs problématiques rencontrées dans les applications modernes du Reinforcement Learning :

- apprentissage sans données annotées ;
- prise de décision séquentielle ;
- optimisation d'une stratégie à long terme ;
- réglage d'hyperparamètres ;
- comparaison d'algorithmes ;
- déploiement d'un modèle d'intelligence artificielle.

Il constitue ainsi un excellent exercice pour comprendre les mécanismes fondamentaux du Reinforcement Learning.

---

## Les objectifs pédagogiques

Au travers de ce projet, plusieurs compétences sont mobilisées :

- comprendre les principes du Reinforcement Learning ;
- utiliser une bibliothèque spécialisée (Stable Baselines3) ;
- entraîner et comparer plusieurs algorithmes ;
- analyser les performances obtenues ;
- construire une API d'inférence avec FastAPI ;
- développer un tableau de bord de visualisation avec Streamlit.

---

# Architecture générale du projet

```text
                    Gymnasium
                        │
                        ▼
                LunarLander-v3
                        │
                        ▼
             Stable Baselines3
               ┌────────┴────────┐
               │                 │
               ▼                 ▼
             DQN               PPO
               │                 │
               └────────┬────────┘
                        ▼
             Évaluation des modèles
                        ▼
             Sélection du meilleur
                        ▼
            API FastAPI + Dashboard
```

---

# Technologies utilisées

| Technologie | Rôle |
|-------------|------|
| Python | Langage principal |
| Gymnasium | Environnement de Reinforcement Learning |
| Stable Baselines3 | Implémentation des algorithmes RL |
| PyTorch | Backend Deep Learning |
| NumPy | Calcul numérique |
| Matplotlib | Visualisation des résultats |
| FastAPI | API REST |
| Streamlit | Interface utilisateur |
| ImageIO | Génération des vidéos |

---

# Pourquoi le Reinforcement Learning ?

Le problème étudié consiste à prendre une succession de décisions.

Chaque action influence directement les états futurs.

Par exemple :

```text
Allumer le moteur principal
          │
          ▼
Réduire la vitesse verticale
          │
          ▼
Corriger l'inclinaison
          │
          ▼
Stabiliser la trajectoire
          │
          ▼
Atterrir avec succès
```

Une mauvaise décision prise au début peut provoquer un crash plusieurs secondes plus tard.

Le Reinforcement Learning est spécifiquement conçu pour résoudre ce type de problème.

---

## Pourquoi pas un apprentissage supervisé ?

En apprentissage supervisé, chaque exemple possède une réponse correcte.

Par exemple :

```text
Image
   │
   ▼
Chat
```

Dans LunarLander, aucune base de données ne fournit :

```text
État
   │
   ▼
Bonne action
```

Pour un même état, plusieurs actions peuvent être pertinentes selon la stratégie choisie.

Le Reinforcement Learning permet à l'agent de découvrir progressivement la meilleure politique sans disposer d'exemples préalablement annotés.

---

## Pourquoi ne pas programmer directement des règles ?

Une solution classique consisterait à écrire des règles telles que :

```python
if altitude < ...
    ...

if vitesse > ...
    ...

if angle > ...
    ...
```

Cette approche devient rapidement difficile à maintenir.

En effet :

- plusieurs variables évoluent simultanément ;
- une décision dépend du contexte global ;
- les conséquences d'une action peuvent apparaître plusieurs secondes plus tard.

Le nombre de règles deviendrait rapidement très important.

Le Reinforcement Learning permet d'apprendre automatiquement une stratégie adaptée.

---

# Les enjeux du projet

À travers cette expérimentation, plusieurs questions sont étudiées :

- Quelle approche apprend le plus rapidement ?
- Quel algorithme est le plus stable ?
- Lequel obtient les meilleures récompenses ?
- Quels hyperparamètres influencent le plus l'apprentissage ?
- Pourquoi certains algorithmes convergent-ils mieux que d'autres ?

Ces questions guideront l'ensemble des expérimentations présentées dans ce document.

---

# À retenir

!!! success "Points clés"

    - Le projet porte sur la comparaison de deux approches du Reinforcement Learning.
    - L'objectif est d'apprendre une politique permettant d'atterrir automatiquement.
    - Aucun exemple de bonne action n'est fourni à l'agent.
    - L'apprentissage repose uniquement sur les récompenses de l'environnement.
    - Les performances de DQN et PPO sont comparées sur le même environnement afin d'identifier la solution la plus adaptée.

---

# Questions possibles du jury

??? question "Pourquoi avoir choisi le Reinforcement Learning ?"

    Parce que le problème consiste à prendre une succession de décisions dont les conséquences apparaissent sur le long terme. Le Reinforcement Learning est spécifiquement conçu pour optimiser ce type de problème.

---

??? question "Pourquoi comparer DQN et PPO ?"

    DQN et PPO représentent deux familles majeures du Reinforcement Learning. Les comparer permet d'étudier leurs différences de fonctionnement, leurs performances et leur stabilité sur un même environnement.

---

??? question "Quel est l'objectif principal du projet ?"

    Développer un agent capable d'apprendre à piloter un module lunaire de manière autonome puis comparer deux algorithmes de Reinforcement Learning afin d'identifier celui offrant les meilleures performances.
