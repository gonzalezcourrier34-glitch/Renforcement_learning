# Les Markov Decision Process (MDP)

> Comprendre le modèle mathématique sur lequel reposent les algorithmes de Reinforcement Learning.

---

# Pourquoi parler des MDP ?

Avant de développer un algorithme de Reinforcement Learning, il faut pouvoir décrire mathématiquement le problème à résoudre.

Pour cela, on utilise un modèle appelé **Markov Decision Process (MDP)**.

Une MDP définit précisément :

* ce que l'agent observe ;
* les actions qu'il peut effectuer ;
* la manière dont l'environnement évolue ;
* les récompenses obtenues ;
* l'objectif à optimiser.

Les algorithmes **DQN** et **PPO** ne sont finalement que deux méthodes différentes permettant de résoudre une MDP.

---

# Définition

Une MDP est définie par cinq éléments :

[
(S, A, P, R, \gamma)
]

où :

| Symbole | Signification                         |
| ------- | ------------------------------------- |
| **S**   | Ensemble des états (*States*)         |
| **A**   | Ensemble des actions (*Actions*)      |
| **P**   | Fonction de transition                |
| **R**   | Fonction de récompense                |
| **γ**   | Facteur de remise (*Discount Factor*) |

Ces cinq éléments suffisent à décrire complètement un problème de Reinforcement Learning.

---

# La propriété de Markov

La caractéristique essentielle d'une MDP est la **propriété de Markov**.

Elle affirme que :

> L'état actuel contient toute l'information nécessaire pour prendre la meilleure décision.

Autrement dit :

L'avenir dépend uniquement de l'état présent.

Il ne dépend pas directement des états passés.

Mathématiquement :

[
P(S_{t+1}|S_t)=P(S_{t+1}|S_0,S_1,...,S_t)
]

Autrement dit :

Connaître tout l'historique n'apporte aucune information supplémentaire si l'on connaît déjà l'état actuel.

---

# Pourquoi cette propriété est-elle importante ?

Imaginons que l'on conduise une voiture.

Pour décider d'appuyer sur le frein, on regarde :

* la vitesse actuelle ;
* la distance avec le véhicule devant ;
* notre position.

On ne regarde pas nécessairement où se trouvait la voiture il y a dix secondes.

L'état actuel contient déjà les informations utiles.

C'est exactement le principe utilisé en Reinforcement Learning.

---

# LunarLander respecte-t-il la propriété de Markov ?

Oui.

À chaque instant, l'environnement fournit :

* la position ;
* la vitesse ;
* l'orientation ;
* la vitesse de rotation ;
* les contacts avec le sol.

Ces informations suffisent à prédire l'évolution du système après une action.

Le réseau n'a donc pas besoin de connaître les états précédents.

---

# Les états (S)

Les états représentent toutes les situations possibles de l'environnement.

Dans LunarLander, un état correspond au vecteur :

```
Position X
Position Y
Vitesse X
Vitesse Y
Angle
Vitesse angulaire
Contact gauche
Contact droit
```

Chaque combinaison de ces variables représente un état différent.

---

# Pourquoi parle-t-on d'un espace d'états continu ?

La plupart des variables sont réelles.

Par exemple :

```
Altitude = 1.245 m

Angle = -0.318 rad

Vitesse = 2.764 m/s
```

Ces valeurs peuvent prendre une infinité de possibilités.

On parle donc d'un **espace d'états continu**.

Cette caractéristique explique pourquoi une simple table de Q-Learning devient impossible à utiliser sur LunarLander.

---

# Les actions (A)

Une action représente une décision prise par l'agent.

Dans LunarLander :

| Action | Description                 |
| ------ | --------------------------- |
| 0      | Ne rien faire               |
| 1      | Activer le moteur gauche    |
| 2      | Activer le moteur principal |
| 3      | Activer le moteur droit     |

Contrairement aux états, les actions sont **discrètes**.

L'agent choisit toujours une action parmi quatre possibilités.

---

# Les transitions (P)

Une transition décrit la manière dont l'environnement évolue après une action.

Schématiquement :

```
État actuel

+

Action

↓

Nouvel état
```

Exemple :

```
Altitude = 10 m

↓

Moteur principal

↓

Altitude = 9.6 m

↓

Vitesse verticale réduite
```

Cette évolution est calculée par le moteur physique de Gymnasium.

L'algorithme n'a jamais accès directement à cette fonction de transition.

Il l'apprend indirectement grâce à l'expérience.

---

# Les récompenses (R)

Après chaque action, l'environnement calcule une récompense.

Cette récompense indique à l'agent si son action était favorable ou non.

Exemple :

```
Bonne trajectoire

↓

Reward positive

---------------

Crash

↓

Reward fortement négative
```

L'objectif de l'agent est de maximiser la somme de toutes les récompenses obtenues durant un épisode.

---

# Le facteur de remise (γ)

Le facteur de remise, appelé **Discount Factor**, permet de définir l'importance accordée aux récompenses futures.

La récompense cumulée est calculée par :

[
G_t=R_t+\gamma R_{t+1}+\gamma^2R_{t+2}+...
]

---

# Pourquoi utiliser γ ?

Sans facteur de remise :

Toutes les récompenses futures auraient exactement la même importance.

Cela compliquerait fortement l'apprentissage.

Le facteur γ permet de donner davantage de poids aux récompenses proches tout en conservant une vision à long terme.

---

# Exemple

Supposons deux stratégies.

## Stratégie A

```
+100

immédiatement
```

## Stratégie B

```
+10

pendant

20 étapes
```

Avec un γ élevé, l'agent pourra préférer la seconde stratégie, car elle procure un meilleur gain global.

---

# Pourquoi choisir γ = 0,99 ?

Dans LunarLander, une décision influence souvent les dizaines d'étapes suivantes.

Un γ proche de 1 permet donc de prendre en compte les conséquences à long terme tout en conservant un apprentissage stable.

---

# Les limites du modèle MDP

Une MDP suppose que :

* l'état est parfaitement connu ;
* la propriété de Markov est respectée.

Dans certains problèmes réels, ces hypothèses ne sont pas toujours vérifiées.

Par exemple :

* robotique avec capteurs bruités ;
* jeux où une partie de l'information est cachée ;
* navigation avec visibilité limitée.

On parle alors de **POMDP** (*Partially Observable Markov Decision Process*).

LunarLander reste cependant un excellent exemple de MDP.

---

# À retenir

!!! success "Points clés"

```
- Une MDP est le modèle mathématique du Reinforcement Learning.
- Elle est définie par les états, les actions, les transitions, les récompenses et le facteur γ.
- LunarLander respecte la propriété de Markov.
- Les états sont continus tandis que les actions sont discrètes.
- DQN et PPO cherchent tous deux à résoudre cette même MDP.
```

---

# Questions du jury

??? question "Pourquoi LunarLander est-il modélisé par une MDP ?"

```
Parce que l'état courant contient toutes les informations nécessaires pour prendre une décision. Les états précédents n'apportent pas d'information supplémentaire.
```

---

??? question "Pourquoi γ est-il important ?"

```
Il permet de contrôler l'importance accordée aux récompenses futures. Un γ élevé favorise une stratégie à long terme, tandis qu'un γ faible privilégie les gains immédiats.
```

---

??? question "Quelle est la différence entre états continus et actions discrètes ?"

```
Les états peuvent prendre une infinité de valeurs réelles (position, vitesse, angle), alors que les actions sont limitées à quatre possibilités définies par l'environnement.
```

---

## Conclusion

Maintenant que le problème est défini mathématiquement, il reste à déterminer comment apprendre une politique optimale.

Deux approches seront étudiées dans ce projet :

* **Deep Q-Network (DQN)**, qui apprend la valeur des actions.
* **Proximal Policy Optimization (PPO)**, qui apprend directement une politique de décision.

Les deux chapitres suivants présenteront en détail ces deux familles d'algorithmes ainsi que les raisons ayant motivé leur comparaison.
