# Le Reinforcement Learning

> Comprendre les principes fondamentaux avant d'étudier les algorithmes DQN et PPO.

---

# Pourquoi le Reinforcement Learning ?

Le Reinforcement Learning (RL) est une branche du Machine Learning dans laquelle un agent apprend à prendre des décisions en interagissant directement avec un environnement.

Contrairement à un modèle supervisé, aucune réponse correcte n'est fournie.

L'agent apprend progressivement grâce aux conséquences de ses propres actions.

Chaque décision peut influencer les états futurs ainsi que la récompense finale.

---

# Les trois grandes familles du Machine Learning

Avant de parler de Reinforcement Learning, il est utile de le replacer parmi les différentes approches du Machine Learning.

| Type | Objectif | Données |
|-------|----------|----------|
| Supervised Learning | Prédire une sortie connue | Données annotées |
| Unsupervised Learning | Découvrir une structure | Données non annotées |
| Reinforcement Learning | Apprendre une stratégie | Interaction avec un environnement |

---

## Machine Learning supervisé

En apprentissage supervisé, chaque exemple possède une réponse correcte.

Exemple :

```text
Image
   │
   ▼
 Chat
```

Le modèle apprend simplement à reproduire cette réponse.

---

## Machine Learning non supervisé

Ici, aucune réponse n'est connue.

Le modèle cherche lui-même une organisation dans les données.

Par exemple :

- clustering ;
- réduction de dimension ;
- détection d'anomalies.

---

## Reinforcement Learning

Le Reinforcement Learning fonctionne différemment.

L'agent ne reçoit jamais la bonne réponse.

Il doit apprendre seul en expérimentant.

Le seul retour fourni est une récompense.

---

# Les éléments d'un problème de Reinforcement Learning

Tout problème de RL repose sur cinq éléments.

```text
        Environnement
              ▲
              │
              │ Reward
              │
              ▼
Agent ─────► Action
  ▲            │
  │            ▼
  └──── Observation
```

L'agent interagit en permanence avec son environnement.

---

# L'agent

L'agent est l'intelligence artificielle.

Son objectif est de prendre les meilleures décisions possibles.

Dans ce projet :

> l'agent est le pilote automatique du module lunaire.

Il ne connaît pas les règles de la physique.

Il apprend uniquement par l'expérience.

---

# L'environnement

L'environnement représente le monde dans lequel évolue l'agent.

Dans notre projet :

> LunarLander-v3.

L'environnement est responsable de :

- la physique ;
- les collisions ;
- les récompenses ;
- les observations ;
- les conditions d'arrêt.

L'algorithme n'a aucun contrôle sur ces éléments.

---

# L'état (State)

À chaque instant, l'environnement décrit la situation actuelle.

Cette description est appelée **état**.

Dans LunarLander :

```
Position X
Position Y
Vitesse X
Vitesse Y
Angle
Rotation
Contact gauche
Contact droit
```

L'ensemble de ces variables constitue un **vecteur d'état**.

Le réseau de neurones reçoit uniquement ce vecteur.

Il ne voit jamais directement la scène.

---

# L'action

À partir de l'état courant,

l'agent choisit une action.

Dans LunarLander :

```
0 Ne rien faire

1 Moteur gauche

2 Moteur principal

3 Moteur droit
```

Cette décision modifie immédiatement l'environnement.

---

# La récompense

Après chaque action,

l'environnement renvoie une récompense.

Cette récompense indique si l'action était bénéfique ou non.

Le Reinforcement Learning ne cherche pas à maximiser une récompense immédiate.

Il cherche à maximiser la récompense **totale** obtenue au cours d'un épisode.

---

# Le nouvel état

Après avoir exécuté l'action,

la physique est simulée.

L'environnement calcule :

- la nouvelle position ;
- la nouvelle vitesse ;
- la nouvelle orientation.

Le nouvel état est alors renvoyé à l'agent.

---

# Le cycle complet

Le Reinforcement Learning suit toujours le même cycle.

```text
Observation

↓

Décision

↓

Action

↓

Nouvel état

↓

Reward

↓

Nouvelle observation
```

Ce cycle est répété plusieurs centaines de milliers de fois.

Petit à petit,

l'agent améliore sa stratégie.

---

# L'épisode

Un épisode correspond à une tentative complète.

Dans LunarLander,

un épisode commence par :

```python
env.reset()
```

Il se termine lorsque :

- le module atterrit ;
- le module s'écrase ;
- le temps maximal est atteint.

Chaque nouvel épisode permet à l'agent de découvrir de nouvelles situations.

---

# La politique (Policy)

La politique représente la stratégie suivie par l'agent.

Autrement dit :

> Quelle action choisir dans chaque situation ?

On la note généralement :

\[
\pi(a|s)
\]

Elle signifie :

> probabilité de choisir l'action **a** lorsque l'on se trouve dans l'état **s**.

Toute la différence entre DQN et PPO vient justement de la manière dont ils apprennent cette politique.

---

# L'objectif du Reinforcement Learning

L'agent ne cherche pas simplement à obtenir une récompense immédiate.

Il cherche à maximiser la somme des récompenses futures.

On parle de **retour cumulé** (*Return*).

\[
G_t = R_t+\gamma R_{t+1}+\gamma^2R_{t+2}+...
\]

Cette formule sera au cœur des algorithmes DQN et PPO.

---

# Pourquoi est-ce difficile ?

Une bonne action n'apporte pas toujours une récompense immédiate.

Par exemple :

```text
Allumer le moteur

↓

Consommer du carburant

↓

Petite pénalité

↓

Éviter un crash

↓

Grosse récompense finale
```

L'algorithme doit apprendre qu'une petite perte aujourd'hui peut conduire à un meilleur résultat demain.

C'est toute la difficulté du Reinforcement Learning.

---

# À retenir

!!! success "Points clés"

    - L'agent apprend en interagissant avec son environnement.
    - Il ne connaît jamais la bonne action.
    - L'environnement fournit uniquement une récompense.
    - Une politique représente la stratégie de décision.
    - L'objectif est de maximiser la récompense cumulée.
    - Les algorithmes DQN et PPO résolvent ce problème de deux manières différentes.

---

# Questions du jury

??? question "Quelle est la différence entre le Machine Learning supervisé et le Reinforcement Learning ?"

    En apprentissage supervisé, chaque exemple possède une réponse correcte. En Reinforcement Learning, l'agent ne reçoit que des récompenses et doit découvrir lui-même la meilleure stratégie.

---

??? question "Pourquoi parle-t-on de politique ?"

    Parce que l'objectif n'est pas de prédire une valeur mais d'apprendre une stratégie permettant de choisir la meilleure action dans chaque situation.

---

??? question "Pourquoi les récompenses sont-elles importantes ?"

    Elles constituent le seul signal d'apprentissage. Sans récompense, l'agent ne pourrait pas savoir si ses actions améliorent ou dégradent sa stratégie.