# LunarLander-v3

> Comprendre l'environnement avant de comprendre les algorithmes.

---

# Pourquoi commencer par l'environnement ?

Avant de choisir un algorithme de Reinforcement Learning, il est indispensable d'étudier le problème à résoudre.

Un algorithme de RL n'est jamais choisi indépendamment de son environnement.

Le type d'observations, d'actions, de récompenses et la dynamique du système influencent directement le choix de l'algorithme.

Dans ce projet, l'environnement utilisé est **LunarLander-v3**, fourni par **Gymnasium**.

---

# Présentation de LunarLander

LunarLander simule l'atterrissage d'un module lunaire dans un environnement physique.

L'objectif est simple :

> Poser le module sur la plateforme centrale sans le détruire.

En pratique, cela est beaucoup plus difficile qu'il n'y paraît.

Le module est soumis :

- à la gravité ;
- à son inertie ;
- à la poussée des moteurs ;
- aux rotations ;
- aux vitesses horizontales et verticales.

Chaque action modifie simultanément plusieurs de ces paramètres.

L'agent doit donc apprendre à contrôler un système dynamique complexe.

---

# Pourquoi avoir choisi LunarLander ?

Plusieurs environnements existent dans Gymnasium.

| Environnement | Difficulté | Objectif |
|---------------|-----------|----------|
| FrozenLake | ⭐ | Apprendre les bases du RL |
| CartPole | ⭐⭐ | Stabiliser une tige |
| MountainCar | ⭐⭐⭐ | Utiliser l'inertie |
| **LunarLander** | ⭐⭐⭐⭐ | Contrôle complet d'un système dynamique |

LunarLander constitue un excellent compromis.

Il est :

- suffisamment complexe pour comparer plusieurs algorithmes ;
- suffisamment rapide pour être entraîné sur un ordinateur personnel ;
- largement utilisé comme benchmark scientifique.

Il est donc parfaitement adapté à une comparaison entre **DQN** et **PPO**.

---

# Le déroulement d'un épisode

Chaque épisode suit toujours le même cycle.

```text
Reset()

        │

        ▼

Nouvel état

        │

        ▼

Choix d'une action

        │

        ▼

Simulation physique

        │

        ▼

Nouvel état

+

Reward

+

Done

        │

        ▼

Nouvelle décision
```

Ce cycle est répété jusqu'à ce que :

- le module atterrisse ;
- le module s'écrase ;
- ou que le nombre maximal d'étapes soit atteint.

---

# Les observations

À chaque étape, Gymnasium renvoie un vecteur composé de **8 observations**.

| Observation | Description |
|--------------|-------------|
| Position X | Position horizontale |
| Position Y | Altitude |
| Vitesse X | Vitesse horizontale |
| Vitesse Y | Vitesse verticale |
| Angle | Inclinaison du module |
| Vitesse angulaire | Rotation |
| Contact jambe gauche | 0 ou 1 |
| Contact jambe droite | 0 ou 1 |

Ces huit variables représentent **l'état** (*state*) de l'environnement.

---

# Pourquoi seulement 8 observations ?

Cette question revient très souvent en soutenance.

Le réseau n'a pas besoin d'une image.

Pourquoi ?

Parce que ces huit variables décrivent déjà complètement la situation physique du module.

À partir de ces informations, il est possible de connaître :

- où se trouve le module ;
- où il se dirige ;
- comment il est orienté ;
- s'il touche le sol.

Une image apporterait beaucoup d'informations redondantes.

Elle augmenterait considérablement le temps d'entraînement sans améliorer significativement les performances.

---

# Les actions

L'agent peut choisir une action parmi quatre possibilités.

| Action | Effet |
|----------|------|
| 0 | Ne rien faire |
| 1 | Activer le moteur gauche |
| 2 | Activer le moteur principal |
| 3 | Activer le moteur droit |

Ces actions sont **discrètes**.

Une seule peut être exécutée à chaque étape.

---

# Pourquoi des actions discrètes ?

Ce point est essentiel.

Il existe deux grandes familles d'environnements.

## Actions discrètes

Exemple :

```text
Choisir

↓

0

1

2

3
```

Le nombre d'actions est limité.

---

## Actions continues

Exemple :

```text
Poussée =

63,284 %
```

Il existe alors une infinité de possibilités.

---

Dans LunarLander, les actions sont discrètes.

C'est une des raisons pour lesquelles **DQN peut être utilisé**.

À l'inverse, des algorithmes comme SAC ou TD3 sont principalement conçus pour des actions continues.

---

# Les récompenses

Le Reinforcement Learning repose entièrement sur les récompenses.

Après chaque action, Gymnasium calcule une récompense.

Cette récompense guide progressivement l'apprentissage.

Le principe est simple :

- une bonne action augmente la récompense ;
- une mauvaise action la diminue.

---

## Que récompense LunarLander ?

L'environnement attribue notamment :

✅ une récompense lorsque le module se rapproche de la plateforme ;

✅ une récompense lorsque l'atterrissage est stable ;

✅ une récompense lorsque les deux jambes touchent le sol.

À l'inverse :

❌ une pénalité lorsque le module s'éloigne ;

❌ une pénalité lorsqu'il s'incline fortement ;

❌ une pénalité lorsqu'il utilise inutilement ses moteurs ;

❌ une très forte pénalité lorsqu'il s'écrase.

L'objectif est donc d'apprendre une stratégie permettant d'obtenir la récompense cumulée la plus élevée.

---

# Quand un épisode se termine-t-il ?

Un épisode prend fin lorsque l'une des conditions suivantes est remplie :

- le module atterrit correctement ;
- le module s'écrase ;
- le module quitte la zone de simulation ;
- le nombre maximal d'étapes est atteint.

À ce moment-là, Gymnasium renvoie :

```python
terminated = True

ou

truncated = True
```

L'environnement est ensuite réinitialisé avec :

```python
env.reset()
```

---

# Pourquoi LunarLander est-il difficile ?

Contrairement à CartPole ou FrozenLake, LunarLander nécessite de contrôler simultanément plusieurs phénomènes physiques.

L'agent doit :

- ralentir sa descente ;
- corriger sa dérive horizontale ;
- contrôler son angle ;
- limiter sa rotation ;
- économiser son carburant.

Une action optimale à un instant donné peut devenir catastrophique quelques secondes plus tard.

Le problème est donc fortement **séquentiel**, ce qui justifie l'utilisation du Reinforcement Learning.

---

# Pourquoi cet environnement est-il adapté à une comparaison DQN / PPO ?

LunarLander présente plusieurs caractéristiques intéressantes.

- observations continues ;
- actions discrètes ;
- récompenses denses ;
- dynamique complexe ;
- épisodes relativement courts.

Ces propriétés permettent de comparer efficacement deux approches différentes du Reinforcement Learning.

Dans ce projet, cela permet d'étudier :

- la vitesse d'apprentissage ;
- la stabilité ;
- les performances finales ;
- la capacité de généralisation de DQN et PPO.

---

# À retenir

!!! success "Points clés"

    - LunarLander est un benchmark du Reinforcement Learning.
    - L'état est décrit par 8 observations.
    - L'agent dispose de 4 actions discrètes.
    - Les récompenses guident l'apprentissage.
    - Les décisions sont séquentielles et influencent les états futurs.
    - Cet environnement est particulièrement adapté à la comparaison entre DQN et PPO.

---

# Questions du jury

??? question "Pourquoi avoir choisi LunarLander ?"

    Parce qu'il constitue un benchmark de référence en Reinforcement Learning. Il est suffisamment complexe pour mettre en évidence les différences entre plusieurs algorithmes tout en restant compatible avec un entraînement sur un ordinateur personnel.

---

??? question "Pourquoi seulement 8 observations ?"

    Parce que ces huit variables décrivent complètement l'état physique du module. Elles contiennent toutes les informations nécessaires à la prise de décision.

---

??? question "Pourquoi les actions sont-elles discrètes ?"

    Parce que l'environnement Gymnasium a été conçu ainsi. L'agent choisit une action parmi quatre possibilités. Cette caractéristique rend notamment DQN applicable.

---

??? question "Qui décide des récompenses ?"

    Les récompenses sont définies par l'environnement Gymnasium. L'algorithme n'invente pas les récompenses ; il apprend simplement à maximiser leur somme au cours d'un épisode.