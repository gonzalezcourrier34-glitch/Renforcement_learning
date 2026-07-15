# Les grandes familles d'algorithmes de Reinforcement Learning

> Comprendre pourquoi plusieurs approches existent et pourquoi DQN et PPO ont été retenus dans ce projet.

---

# Pourquoi existe-t-il plusieurs algorithmes ?

Tous les algorithmes de Reinforcement Learning poursuivent le même objectif :

> apprendre une politique permettant de maximiser la récompense cumulée.

En revanche, ils ne résolvent pas ce problème de la même manière.

Certaines approches cherchent à estimer la **valeur des actions**.

D'autres apprennent directement une **politique de décision**.

Ces différences expliquent pourquoi plusieurs familles d'algorithmes coexistent aujourd'hui.

---

# Deux grandes approches

Les algorithmes modernes peuvent être regroupés en deux familles principales.

```text
             Reinforcement Learning

                    │

        ┌───────────┴────────────┐

        ▼                        ▼

 Value-Based             Policy-Based

        │                        │

      DQN                      PPO
```

Ces deux approches ont été comparées dans ce projet.

---

# Les méthodes Value-Based

Le principe est simple.

L'algorithme ne cherche pas directement à apprendre quoi faire.

Il cherche d'abord à répondre à une question :

> Quelle est la valeur de chaque action ?

Autrement dit :

> Si je réalise cette action maintenant, quel sera le gain total attendu ?

Cette valeur est appelée **Q-value**.

Elle est notée :

[
Q(s,a)
]

où :

* **s** représente l'état courant ;
* **a** représente une action.

---

# Comment une méthode Value-Based prend-elle une décision ?

Le réseau estime la valeur de toutes les actions possibles.

Par exemple :

| Action           | Valeur estimée |
| ---------------- | -------------: |
| Rien faire       |            5.4 |
| Moteur gauche    |            8.2 |
| Moteur principal |           14.6 |
| Moteur droit     |            6.1 |

L'algorithme choisit ensuite simplement l'action ayant la valeur la plus élevée.

Dans cet exemple :

> moteur principal.

---

# Avantages

Les méthodes Value-Based présentent plusieurs qualités.

* concept relativement simple ;
* très efficaces lorsque les actions sont discrètes ;
* bonnes performances sur de nombreux benchmarks.

---

# Limites

Elles présentent également plusieurs limites.

Lorsque le nombre d'actions devient très important, il devient difficile d'estimer la valeur de chacune d'elles.

Elles sont donc principalement utilisées lorsque les actions sont discrètes.

---

# DQN appartient à cette famille

Le Deep Q-Network est une méthode Value-Based.

Son objectif est d'apprendre :

[
Q(s,a)
]

Le réseau ne prédit pas directement une action.

Il prédit la valeur de chaque action possible.

L'action choisie est celle dont la valeur estimée est la plus élevée.

---

# Les méthodes Policy-Based

Les méthodes Policy-Based adoptent une philosophie différente.

Elles ne cherchent plus à estimer la valeur des actions.

Elles apprennent directement une politique de décision.

Cette politique est notée :

[
\pi(a|s)
]

Elle représente la probabilité de choisir l'action **a** lorsque l'agent se trouve dans l'état **s**.

---

# Comment une méthode Policy-Based prend-elle une décision ?

Au lieu de produire une valeur pour chaque action, le réseau produit directement une politique.

Exemple :

| Action           | Probabilité |
| ---------------- | ----------: |
| Rien faire       |         2 % |
| Moteur gauche    |         8 % |
| Moteur principal |        86 % |
| Moteur droit     |         4 % |

Le réseau apprend donc directement quelle action privilégier.

---

# Pourquoi cette approche est-elle intéressante ?

Elle fonctionne aussi bien :

* avec des actions discrètes ;
* qu'avec des actions continues.

Elle est généralement plus stable que les méthodes Value-Based sur des problèmes complexes.

---

# PPO appartient à cette famille

PPO n'apprend pas une Q-value.

Il apprend directement une politique.

Son objectif est de modifier progressivement cette politique afin d'améliorer les performances sans provoquer de changements trop importants entre deux mises à jour.

C'est précisément ce mécanisme qui explique son excellente stabilité.

---

# Pourquoi avoir choisi DQN et PPO ?

L'objectif du projet était de comparer deux approches différentes du Reinforcement Learning.

| DQN                                       | PPO                               |
| ----------------------------------------- | --------------------------------- |
| Value-Based                               | Policy-Based                      |
| Apprend des Q-values                      | Apprend directement une politique |
| Très performant sur les actions discrètes | Très robuste et stable            |
| Replay Buffer                             | Pas de Replay Buffer              |
| Target Network                            | Optimisation par clipping         |

Comparer ces deux familles permet de mieux comprendre leurs différences de fonctionnement et leurs performances sur un même environnement.

---

# Pourquoi ne pas avoir choisi SAC ou TD3 ?

SAC et TD3 sont principalement conçus pour les espaces d'actions continus.

Or LunarLander-v3 propose uniquement quatre actions discrètes.

DQN et PPO constituent donc un choix beaucoup plus pertinent.

---

# À retenir

!!! success "Points clés"

```
- Les algorithmes de Reinforcement Learning ne fonctionnent pas tous de la même manière.
- DQN apprend la valeur des actions.
- PPO apprend directement une politique.
- Les deux approches répondent au même problème mais avec des stratégies différentes.
- Leur comparaison constitue l'objectif principal de ce projet.
```

---

# Questions du jury

??? question "Pourquoi comparer DQN et PPO ?"

```
Parce qu'ils représentent deux familles majeures du Reinforcement Learning. Cette comparaison permet d'étudier leurs différences de fonctionnement, leur stabilité et leurs performances sur un même environnement.
```

---

??? question "Quelle est la principale différence entre DQN et PPO ?"

```
DQN apprend la valeur des actions avant de choisir la meilleure, tandis que PPO apprend directement une politique indiquant quelle action effectuer dans chaque situation.
```

---

## Conclusion

Les deux familles d'algorithmes étant maintenant présentées, les chapitres suivants détailleront leur fonctionnement interne.

Nous commencerons par **Deep Q-Network (DQN)**, première approche étudiée dans ce projet.
