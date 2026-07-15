# Les hyperparamètres

> Comprendre les principaux hyperparamètres utilisés dans ce projet et justifier les valeurs choisies.

---

# Pourquoi les hyperparamètres sont-ils importants ?

Contrairement aux poids d'un réseau de neurones, les hyperparamètres ne sont pas appris automatiquement.

Ils sont définis avant l'entraînement et influencent directement :

* la vitesse d'apprentissage ;
* la stabilité ;
* la qualité de la politique finale.

Un mauvais réglage peut empêcher complètement l'agent d'apprendre.

À l'inverse, des hyperparamètres adaptés permettent d'obtenir une convergence plus rapide et de meilleures performances.

---

# Les hyperparamètres de DQN

## Learning Rate

### Définition

Le **Learning Rate** contrôle l'amplitude des mises à jour des poids du réseau.

À chaque calcul de gradient, les poids sont modifiés selon cette valeur.

### Valeur utilisée

```python
learning_rate = 1e-4
```

### Pourquoi ce choix ?

Une valeur faible permet un apprentissage plus stable.

DQN étant relativement sensible aux oscillations, un taux d'apprentissage trop élevé peut empêcher la convergence.

### Si la valeur augmente

* apprentissage plus rapide ;
* mais risque d'instabilité ;
* possibilité de divergence.

### Si la valeur diminue

* apprentissage plus lent ;
* convergence plus stable ;
* temps d'entraînement plus important.

---

## Gamma (γ)

### Définition

Le facteur γ contrôle l'importance accordée aux récompenses futures.

[
G_t = R_t+\gamma R_{t+1}+\gamma^2R_{t+2}+...
]

### Valeur utilisée

```python
gamma = 0.99
```

### Pourquoi ce choix ?

Dans LunarLander, une action influence les nombreuses étapes suivantes.

Un γ élevé encourage donc une stratégie à long terme.

---

## Buffer Size

### Définition

Nombre maximal de transitions stockées dans le Replay Buffer.

### Pourquoi ce choix ?

Un buffer important contient davantage de situations différentes :

* bons atterrissages ;
* crashs ;
* fortes vitesses ;
* rotations importantes.

Le réseau apprend ainsi sur des expériences plus variées.

---

## Batch Size

### Définition

Nombre de transitions utilisées pour calculer une mise à jour.

### Valeur utilisée

```python
batch_size = 128
```

### Pourquoi ce choix ?

128 constitue un bon compromis entre :

* stabilité des gradients ;
* vitesse d'entraînement ;
* consommation mémoire.

---

## Target Update Interval

### Définition

Fréquence de mise à jour du Target Network.

### Pourquoi ce choix ?

Une mise à jour trop fréquente rendrait les deux réseaux quasiment identiques.

À l'inverse, une mise à jour trop rare utiliserait une cible devenue obsolète.

Le compromis choisi permet de conserver un apprentissage stable.

---

## Exploration

### Définition

Contrôle la décroissance de ε durant l'entraînement.

Au début :

beaucoup d'exploration.

À la fin :

principalement de l'exploitation.

Ce mécanisme permet d'éviter que l'agent reste bloqué dans une mauvaise stratégie.

---

# Les hyperparamètres de PPO

## Learning Rate

Comme pour DQN, il contrôle la vitesse d'apprentissage.

Une valeur modérée permet d'améliorer progressivement la politique sans provoquer de changements trop importants.

---

## Gamma (γ)

### Valeur utilisée

```python
gamma = 0.999
```

### Pourquoi une valeur plus élevée que DQN ?

PPO apprend directement une politique.

Un γ très proche de 1 permet de mieux prendre en compte les conséquences à long terme des actions, ce qui est particulièrement pertinent dans LunarLander.

---

## GAE Lambda

### Définition

GAE (*Generalized Advantage Estimation*) permet d'estimer l'avantage d'une action.

### Valeur utilisée

```python
gae_lambda = 0.98
```

### Pourquoi ce choix ?

Cette valeur offre un bon compromis entre :

* biais ;
* variance.

Elle produit des estimations plus stables de l'avantage.

---

## Batch Size

### Valeur utilisée

```python
batch_size = 64
```

### Pourquoi plus petit que DQN ?

PPO réalise plusieurs passes d'optimisation sur les mêmes données.

Un batch plus petit permet davantage de mises à jour et améliore généralement la qualité de l'apprentissage.

---

## Entropy Coefficient

### Définition

L'entropie encourage l'exploration.

### Valeur utilisée

```python
ent_coef = 0.01
```

### Pourquoi ce choix ?

Sans entropie, la politique peut devenir déterministe trop rapidement.

Ce coefficient incite l'agent à continuer d'explorer de nouvelles stratégies pendant l'entraînement.

---

## Nombre de timesteps

### Définition

Nombre total d'interactions entre l'agent et l'environnement durant l'entraînement.

Plus ce nombre est élevé, plus l'agent accumule d'expérience.

Cependant, augmenter le nombre de timesteps accroît également le temps de calcul.

Le choix retenu correspond à un compromis entre performances et durée d'entraînement.

---

# Comparaison des principaux hyperparamètres

| Hyperparamètre | DQN | PPO | Rôle                                |
| -------------- | --- | --- | ----------------------------------- |
| Learning Rate  | ✔   | ✔   | Vitesse d'apprentissage             |
| Gamma          | ✔   | ✔   | Importance des récompenses futures  |
| Batch Size     | ✔   | ✔   | Taille des mini-batchs              |
| Replay Buffer  | ✔   | ❌   | Mémoire des expériences             |
| Target Network | ✔   | ❌   | Stabilisation des cibles            |
| GAE Lambda     | ❌   | ✔   | Estimation de l'avantage            |
| Entropy        | ❌   | ✔   | Encourage l'exploration             |
| Clip Range     | ❌   | ✔   | Limite les changements de politique |

---

# À retenir

!!! success "Points clés"

```
- Les hyperparamètres déterminent le comportement de l'algorithme avant l'entraînement.
- Un mauvais réglage peut empêcher l'apprentissage.
- DQN nécessite des mécanismes spécifiques comme le Replay Buffer et le Target Network.
- PPO introduit des paramètres propres à l'optimisation de la politique, comme GAE et l'entropie.
- Les valeurs retenues dans ce projet correspondent aux recommandations de Stable Baselines3 et ont été ajustées pour obtenir un bon compromis entre stabilité, performances et temps d'entraînement.
```

---

# Questions du jury

??? question "Quel est selon vous l'hyperparamètre le plus important ?"

```
Il n'existe pas un hyperparamètre unique. Le gamma influence fortement la stratégie à long terme, tandis que le learning rate conditionne la stabilité de l'apprentissage. Leur combinaison est essentielle.
```

---

??? question "Pourquoi PPO utilise-t-il GAE alors que DQN ne l'utilise pas ?"

```
Parce que PPO est un algorithme basé sur une politique. Il doit estimer l'avantage des actions afin d'améliorer progressivement cette politique. DQN apprend quant à lui directement des Q-values.
```

---

??? question "Comment avez-vous choisi ces valeurs ?"

```
Les valeurs initiales proviennent des recommandations de Stable Baselines3. Elles ont ensuite été ajustées expérimentalement afin d'obtenir un apprentissage stable et de bonnes performances sur LunarLander.
```
