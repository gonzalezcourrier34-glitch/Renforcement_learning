# Proximal Policy Optimization (PPO)

> Comprendre pourquoi PPO a été développé et pourquoi il est aujourd'hui l'un des algorithmes les plus utilisés en Reinforcement Learning.

---

# Pourquoi un nouvel algorithme ?

À première vue, DQN fonctionne très bien.

Alors pourquoi créer PPO ?

La réponse est simple :

DQN présente plusieurs limites.

Par exemple :

* il fonctionne principalement avec des actions discrètes ;
* il peut devenir instable ;
* il apprend indirectement la politique de décision.

Les chercheurs ont donc cherché une nouvelle approche.

---

# Changer complètement de philosophie

DQN répond à la question :

> Quelle est la meilleure action ?

PPO répond à une autre question :

> Quelle est directement la meilleure stratégie ?

Cette différence est fondamentale.

---

# Deux façons d'apprendre

## DQN

```text
Etat

↓

Calcul des Q-values

↓

Choix de la meilleure action
```

---

## PPO

```text
Etat

↓

Politique

↓

Action
```

PPO ne calcule plus une valeur pour chaque action.

Il apprend directement la stratégie de décision.

---

# La politique

La politique est généralement notée :

[
\pi(a|s)
]

Elle représente :

> la probabilité de choisir l'action **a** lorsque l'on se trouve dans l'état **s**.

Contrairement à DQN,

le réseau ne cherche plus :

> combien vaut une action ?

mais

> quelle action dois-je choisir ?

---

# Exemple

Le réseau reçoit un état.

Il produit directement :

| Action    | Probabilité |
| --------- | ----------: |
| Rien      |         1 % |
| Gauche    |         4 % |
| Principal |        92 % |
| Droite    |         3 % |

Le moteur principal possède ici la probabilité la plus élevée.

Il sera donc choisi dans la majorité des cas.

---

# Pourquoi apprendre directement une politique ?

Imaginons un conducteur.

Deux possibilités existent.

---

## Première approche

Le conducteur évalue toutes les possibilités.

```text
Freiner

=

7

Accélérer

=

2

Tourner

=

5
```

Puis il choisit la meilleure.

C'est exactement ce que fait DQN.

---

## Deuxième approche

Le conducteur apprend directement :

> Dans cette situation,

> je freine.

C'est l'approche de PPO.

---

# Une politique n'est jamais figée

Au début de l'entraînement,

la politique est presque aléatoire.

```text
25 %

25 %

25 %

25 %
```

Toutes les actions sont presque équiprobables.

Au fil de l'entraînement,

les probabilités évoluent progressivement.

Exemple :

```text
2 %

6 %

89 %

3 %
```

La politique devient de plus en plus pertinente.

---

# Pourquoi PPO est-il plus stable ?

Imaginons qu'un agent découvre soudainement une très bonne action.

Sans précaution,

le réseau pourrait modifier complètement sa politique.

Par exemple :

Avant :

```text
Action A

55 %
```

Après une seule mise à jour :

```text
Action A

99 %
```

Cette modification brutale est dangereuse.

Une seule expérience peut alors complètement déséquilibrer l'apprentissage.

---

# L'idée de PPO

PPO signifie :

**Proximal Policy Optimization**.

Le mot important est :

> **Proximal**

Il signifie :

> proche.

Autrement dit :

La nouvelle politique doit toujours rester proche de l'ancienne.

---

# Pourquoi ?

Une politique qui change trop vite devient instable.

Une politique qui évolue progressivement est beaucoup plus robuste.

PPO cherche donc à améliorer la politique...

mais sans jamais la modifier brutalement.

---

# Le clipping

Pour limiter ces changements,

PPO introduit un mécanisme appelé :

**clipping**.

Son rôle est très simple.

Il interdit au réseau de modifier excessivement sa politique.

On peut voir cela comme une ceinture de sécurité.

---

# Une analogie

Imagine un élève qui prépare un examen.

Chaque soir,

il améliore légèrement sa méthode de travail.

Petit à petit,

il progresse.

Maintenant,

imagine qu'il change complètement de méthode tous les jours.

Il risque de ne jamais progresser.

PPO applique exactement cette idée.

Il améliore progressivement la politique.

Jamais brutalement.

---

# L'architecture Actor-Critic

PPO utilise une architecture appelée :

**Actor-Critic**.

Elle repose sur deux réseaux.

---

## L'Actor

L'Actor décide.

Il répond à la question :

> Quelle action choisir ?

---

## Le Critic

Le Critic évalue.

Il répond à la question :

> Cette décision était-elle meilleure que prévu ?

---

# Pourquoi deux réseaux ?

L'Actor apprend plus efficacement lorsqu'il reçoit une évaluation.

Le Critic joue donc le rôle d'un professeur.

Il indique à l'Actor :

* bonne décision ;
* mauvaise décision ;
* décision moyenne.

L'Actor améliore alors progressivement sa politique.

---

# Schéma

```text
                 Etat

                   │

      ┌────────────┴────────────┐

      ▼                         ▼

   Actor                     Critic

      │                         │

      ▼                         ▼

   Action                 Valeur estimée

      │

      ▼

 Environnement

      │

      ▼

 Reward
```

Les deux réseaux travaillent ensemble durant tout l'entraînement.

---

# Pourquoi PPO est-il devenu une référence ?

PPO présente plusieurs avantages.

* très stable ;
* relativement simple à entraîner ;
* peu sensible aux hyperparamètres ;
* compatible avec les actions discrètes et continues ;
* très bonnes performances sur de nombreux benchmarks.

C'est aujourd'hui l'un des algorithmes les plus utilisés en Reinforcement Learning.

---

# Pourquoi PPO fonctionne mieux sur LunarLander ?

Dans ce projet,

PPO obtient de meilleurs résultats.

Plusieurs raisons expliquent cette différence.

* politique plus stable ;
* optimisation progressive ;
* meilleure gestion de l'exploration ;
* apprentissage moins sensible aux erreurs ponctuelles.

Cette stabilité se retrouve directement dans les courbes d'entraînement.

---

# DQN vs PPO

| DQN                            | PPO                               |
| ------------------------------ | --------------------------------- |
| Apprend des Q-values           | Apprend directement une politique |
| Replay Buffer                  | Pas de Replay Buffer              |
| Target Network                 | Pas de Target Network             |
| ε-greedy                       | Politique probabiliste            |
| Plus sensible aux oscillations | Plus stable                       |
| Actions discrètes              | Actions discrètes et continues    |

---

# À retenir

!!! success "Points clés"

```
- PPO apprend directement une politique.
- Il ne calcule pas de Q-values.
- Il utilise une architecture Actor-Critic.
- Le clipping empêche les changements trop importants de politique.
- Cette approche améliore fortement la stabilité de l'entraînement.
```

---

# Questions du jury

??? question "Pourquoi PPO est-il plus stable que DQN ?"

```
Parce qu'il limite volontairement les modifications de la politique grâce au clipping. Les mises à jour restent progressives, ce qui réduit fortement les risques de divergence.
```

---

??? question "Pourquoi PPO n'a-t-il pas besoin d'un Replay Buffer ?"

```
PPO est un algorithme **on-policy**. Il apprend uniquement à partir des données générées par sa politique actuelle. Les anciennes expériences ne sont donc plus représentatives et ne doivent pas être réutilisées.
```

---

??? question "Pourquoi deux réseaux dans PPO ?"

```
L'Actor choisit les actions tandis que le Critic estime leur qualité. Cette collaboration permet d'obtenir un apprentissage plus rapide et plus stable.
```

---

## Conclusion

DQN et PPO poursuivent exactement le même objectif :

> apprendre une politique permettant de maximiser les récompenses.

Cependant, leur philosophie est profondément différente.

DQN estime la valeur des actions avant de choisir la meilleure.

PPO apprend directement la politique de décision et la fait évoluer progressivement grâce au clipping.

Le chapitre suivant analysera les hyperparamètres utilisés dans ce projet et montrera pourquoi certaines valeurs ont été retenues.
