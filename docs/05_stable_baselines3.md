# Stable Baselines3

> Comprendre ce que fait réellement Stable Baselines3 et pourquoi cette bibliothèque a été choisie.

---

# Pourquoi utiliser Stable Baselines3 ?

Une fois l'environnement choisi, il fallait sélectionner une bibliothèque permettant d'entraîner des agents de Reinforcement Learning.

Pour ce projet, le choix s'est porté sur **Stable Baselines3 (SB3)**.

Stable Baselines3 est aujourd'hui l'une des bibliothèques de référence pour le Reinforcement Learning.

Développée par la communauté **DLR-RM (German Aerospace Center)**, elle propose des implémentations fiables, documentées et largement utilisées des principaux algorithmes de Reinforcement Learning.

Elle repose entièrement sur **PyTorch**, ce qui lui permet de bénéficier des performances de ce framework tout en simplifiant considérablement le développement.

---

# Pourquoi ne pas coder DQN et PPO soi-même ?

Il est tout à fait possible d'implémenter un DQN ou un PPO à partir de zéro.

Cependant, cela représente plusieurs centaines, voire plusieurs milliers de lignes de code.

Il faut notamment développer :

* le réseau de neurones ;
* la boucle d'entraînement ;
* le calcul des gradients ;
* la gestion des récompenses ;
* le Replay Buffer ;
* le Target Network (pour DQN) ;
* la sauvegarde des modèles ;
* les mécanismes d'évaluation.

L'objectif de ce projet n'était pas de réimplémenter un algorithme connu, mais de comprendre son fonctionnement, comparer plusieurs approches et analyser leurs performances.

Stable Baselines3 permet donc de se concentrer sur les aspects scientifiques plutôt que sur l'implémentation bas niveau.

---

# Les algorithmes disponibles

Stable Baselines3 implémente de nombreux algorithmes.

| Algorithme | Famille         | Type d'actions        |
| ---------- | --------------- | --------------------- |
| DQN        | Value-Based     | Discrètes             |
| PPO        | Policy Gradient | Discrètes / Continues |
| A2C        | Actor-Critic    | Discrètes / Continues |
| SAC        | Actor-Critic    | Continues             |
| TD3        | Actor-Critic    | Continues             |
| DDPG       | Actor-Critic    | Continues             |

Dans ce projet, seuls **DQN** et **PPO** ont été étudiés afin de comparer deux approches majeures du Reinforcement Learning.

---

# Ce que j'écris

Dans le notebook, l'entraînement commence simplement par :

```python
model = DQN(...)

# ou

model = PPO(...)
```

À première vue, cette instruction paraît très simple.

Pourtant, derrière cette seule ligne, Stable Baselines3 met en place un ensemble de mécanismes complexes.

---

# Ce que Stable Baselines3 construit automatiquement

Lors de l'initialisation du modèle, SB3 crée notamment :

* le réseau de neurones ;
* l'optimiseur Adam ;
* les fonctions de perte adaptées ;
* les buffers mémoire nécessaires ;
* la boucle d'entraînement ;
* la gestion des épisodes ;
* les mécanismes d'évaluation ;
* la sauvegarde des modèles.

Autrement dit, l'utilisateur ne programme pas directement l'algorithme.

Il configure ses paramètres.

---

# Architecture générale

```text
                model = DQN(...)

                        │

                        ▼

         Stable Baselines3 construit :

                ┌──────────────────┐
                │ Réseau neuronal  │
                ├──────────────────┤
                │ Optimiseur Adam  │
                ├──────────────────┤
                │ Fonction de perte│
                ├──────────────────┤
                │ Replay Buffer    │
                ├──────────────────┤
                │ Target Network   │
                ├──────────────────┤
                │ Boucle d'entraînement │
                └──────────────────┘
```

Pour PPO, certains composants changent :

* disparition du Replay Buffer ;
* disparition du Target Network ;
* ajout du calcul de l'Advantage ;
* optimisation de la politique par clipping.

---

# Le rôle de PyTorch

Stable Baselines3 est entièrement construit sur PyTorch.

PyTorch prend en charge :

* la création des réseaux de neurones ;
* le calcul automatique des gradients ;
* la propagation arrière (*backpropagation*) ;
* l'optimisation des poids ;
* l'utilisation du CPU ou du GPU.

Autrement dit, SB3 délègue toute la partie Deep Learning à PyTorch.

---

# Ce que je contrôle réellement

Une idée reçue consiste à penser que l'on entraîne directement DQN ou PPO.

En réalité, l'utilisateur contrôle principalement :

* le choix de l'algorithme ;
* l'architecture du réseau (si besoin) ;
* les hyperparamètres ;
* la durée d'entraînement ;
* l'environnement ;
* les méthodes d'évaluation.

Le reste est géré automatiquement par la bibliothèque.

---

# Les hyperparamètres

Prenons un exemple :

```python
model = PPO(
    learning_rate=3e-4,
    gamma=0.999,
    batch_size=64,
    ...
)
```

Cette instruction ne crée pas seulement un modèle.

Elle configure également :

* la vitesse d'apprentissage ;
* la manière dont les récompenses futures sont prises en compte ;
* la taille des mini-batchs ;
* la fréquence des mises à jour ;
* plusieurs mécanismes internes de PPO.

Chaque hyperparamètre influence directement la qualité de l'apprentissage.

Ils seront étudiés en détail dans un chapitre spécifique.

---

# Pourquoi Stable Baselines3 est-il devenu une référence ?

Plusieurs raisons expliquent son succès.

## Fiabilité

Les implémentations suivent les publications scientifiques originales.

Les principaux algorithmes sont régulièrement testés.

---

## Reproductibilité

Les résultats sont facilement reproductibles grâce à une gestion rigoureuse des graines aléatoires (*random seeds*) et des paramètres d'entraînement.

---

## Documentation

La documentation est complète.

Chaque algorithme est accompagné :

* d'exemples ;
* d'explications ;
* de recommandations sur les hyperparamètres.

---

## Compatibilité

SB3 fonctionne directement avec les environnements Gymnasium.

Il suffit généralement de quelques lignes pour entraîner un nouvel agent.

---

# Les limites de Stable Baselines3

Malgré ses nombreux avantages, Stable Baselines3 présente certaines limites.

* les mécanismes internes sont masqués ;
* certaines optimisations sont difficiles à personnaliser ;
* comprendre l'algorithme nécessite de lire la documentation ou le code source.

C'est pourquoi il est indispensable de connaître le fonctionnement théorique de DQN et PPO afin de ne pas considérer SB3 comme une simple "boîte noire".

---

# À retenir

!!! success "Points clés"

```
- Stable Baselines3 est une bibliothèque de référence pour le Reinforcement Learning.
- Elle est construite sur PyTorch.
- Elle implémente les principaux algorithmes de RL.
- Elle automatise les mécanismes complexes de l'entraînement.
- Le développeur configure principalement les hyperparamètres et analyse les résultats.
- Comprendre SB3 nécessite également de comprendre les algorithmes qu'elle implémente.
```

---

# Questions du jury

??? question "Pourquoi avoir utilisé Stable Baselines3 ?"

```
Parce qu'il s'agit d'une bibliothèque reconnue, fiable et largement utilisée dans la recherche comme dans l'industrie. Elle permet de se concentrer sur la comparaison des algorithmes et l'analyse des résultats plutôt que sur leur réimplémentation.
```

---

??? question "Qu'est-ce que Stable Baselines3 fait automatiquement ?"

```
SB3 construit le réseau de neurones, initialise l'optimiseur, gère la boucle d'entraînement, calcule les gradients, sauvegarde les modèles et implémente les mécanismes spécifiques à chaque algorithme comme le Replay Buffer ou le Target Network pour DQN.
```

---

??? question "Est-ce que Stable Baselines3 est une boîte noire ?"

```
Non. Même si la bibliothèque masque les détails d'implémentation, il est essentiel de comprendre les principes théoriques des algorithmes afin de pouvoir choisir les bons hyperparamètres, interpréter les résultats et expliquer les performances observées.
```

---

## Conclusion

Stable Baselines3 fournit une implémentation robuste des algorithmes.

Cependant, la compréhension des mécanismes internes reste indispensable.

Les deux chapitres suivants détaillent précisément les deux algorithmes étudiés dans ce projet :

* **Deep Q-Network (DQN)** ;
* **Proximal Policy Optimization (PPO)**.

Leur comparaison constitue le cœur de cette étude.
