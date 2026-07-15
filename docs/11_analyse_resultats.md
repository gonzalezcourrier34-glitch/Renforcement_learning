# Analyse des résultats

> Comprendre les performances obtenues et justifier le choix du modèle final.

---

# Pourquoi analyser les résultats ?

L'entraînement d'un modèle ne constitue pas une fin en soi.

Un modèle peut apprendre :

* rapidement ;
* lentement ;
* de manière stable ;
* ou au contraire devenir instable.

L'analyse des résultats permet de vérifier si l'algorithme apprend réellement une stratégie efficace et de comprendre les raisons de ses performances.

---

# Les indicateurs suivis

Au cours de ce projet, plusieurs éléments ont été observés :

* la récompense moyenne (*Mean Reward*) ;
* la récompense maximale ;
* la stabilité des performances ;
* le nombre d'épisodes réussis ;
* le comportement de l'agent lors des simulations.

Ces indicateurs permettent d'évaluer la qualité de la politique apprise.

---

# La récompense (Reward)

La récompense représente le score obtenu durant un épisode.

Elle correspond à la somme des récompenses reçues à chaque étape.

Dans LunarLander :

* une récompense élevée indique généralement un atterrissage réussi ;
* une récompense faible ou négative traduit un comportement inefficace ou un crash.

---

# Pourquoi utiliser la récompense moyenne ?

Une seule exécution n'est pas représentative.

L'environnement comporte une part d'aléatoire :

* position initiale ;
* orientation ;
* petites variations de trajectoire.

Deux évaluations successives peuvent donc produire des résultats légèrement différents.

Pour obtenir une mesure fiable, plusieurs épisodes sont exécutés puis leur moyenne est calculée.

Cette approche réduit l'influence du hasard.

---

# Pourquoi évaluer sur 100 épisodes ?

Dans ce projet, les modèles sont évalués sur **100 épisodes**.

Ce nombre est suffisant pour obtenir une estimation stable des performances tout en conservant un temps d'évaluation raisonnable.

Une évaluation sur un seul épisode pourrait conduire à une conclusion erronée.

---

# Le seuil de réussite

Dans LunarLander-v3, un agent est généralement considéré comme résolvant l'environnement lorsqu'il obtient une récompense moyenne supérieure à **200**.

Ce seuil est utilisé comme référence dans la communauté du Reinforcement Learning.

L'objectif n'était donc pas uniquement d'obtenir un bon épisode, mais de dépasser durablement cette moyenne.

---

# Comparaison entre DQN et PPO

Les deux modèles ont été entraînés puis évalués dans les mêmes conditions.

Cette comparaison permet d'analyser :

* leur vitesse d'apprentissage ;
* leur stabilité ;
* leur récompense moyenne ;
* leur comportement lors des simulations.

L'utilisation d'un environnement identique garantit une comparaison équitable.

---

# Pourquoi PPO obtient-il de meilleurs résultats ?

Au cours des expérimentations, PPO s'est montré plus stable que DQN.

Plusieurs raisons peuvent expliquer cette différence.

## Une optimisation plus progressive

Grâce au mécanisme de clipping, PPO évite les modifications brutales de la politique.

Les mises à jour sont plus régulières.

---

## Une meilleure stabilité

DQN apprend à partir d'une estimation des Q-values.

De petites erreurs peuvent parfois être amplifiées.

PPO optimise directement la politique, ce qui limite ce phénomène.

---

## Une exploration plus naturelle

DQN repose sur une stratégie ε-greedy.

PPO apprend quant à lui une politique probabiliste.

L'exploration est donc intégrée directement dans le processus d'apprentissage.

---

# Pourquoi DQN reste un excellent algorithme ?

Le fait que PPO obtienne de meilleurs résultats dans ce projet ne signifie pas que DQN soit un mauvais algorithme.

DQN reste :

* plus simple à comprendre ;
* très performant sur de nombreux problèmes à actions discrètes ;
* largement utilisé comme référence pédagogique.

Son étude était donc indispensable pour comprendre l'évolution du Reinforcement Learning.

---

# Pourquoi conserver les deux modèles ?

L'objectif du projet était de comparer deux approches différentes.

Conserver les deux implémentations permet :

* d'observer leurs différences ;
* d'analyser leurs performances ;
* de justifier objectivement le choix du modèle final.

---

# Le modèle retenu

À l'issue des expérimentations, **PPO** a été retenu.

Ce choix est motivé par :

* une meilleure récompense moyenne ;
* une convergence plus stable ;
* un comportement plus régulier lors des simulations.

Le modèle PPO a donc été utilisé pour la génération des vidéos, les simulations et le déploiement via l'API.

---

# Les limites de l'évaluation

Même si les résultats sont satisfaisants, plusieurs limites doivent être mentionnées.

* Les performances sont spécifiques à LunarLander-v3.
* Un autre environnement pourrait conduire à un classement différent.
* Les résultats dépendent des hyperparamètres.
* Le caractère aléatoire de l'apprentissage peut produire de légères variations entre deux entraînements.

Ces limites sont classiques en Reinforcement Learning.

---

# Pistes d'amélioration

Plusieurs améliorations pourraient être envisagées.

## Pour DQN

* Double DQN ;
* Dueling DQN ;
* Prioritized Experience Replay ;
* Rainbow DQN.

Ces variantes améliorent généralement la stabilité et les performances.

---

## Pour PPO

* optimisation automatique des hyperparamètres ;
* entraînement plus long ;
* parallélisation des environnements ;
* recherche systématique des meilleurs paramètres.

---

# À retenir

!!! success "Points clés"

```
- Les performances sont évaluées sur plusieurs épisodes afin de réduire l'influence du hasard.
- Une récompense moyenne est plus représentative qu'un meilleur épisode.
- PPO obtient les meilleurs résultats sur LunarLander-v3.
- DQN reste une excellente référence pour comprendre les méthodes Value-Based.
- Les conclusions doivent toujours être replacées dans le contexte de l'environnement étudié.
```

---

# Questions du jury

??? question "Pourquoi avoir choisi PPO comme modèle final ?"

```
Parce qu'il a obtenu les meilleures performances moyennes tout en présentant une convergence plus stable que DQN. Les simulations montrent également un comportement plus régulier lors des atterrissages.
```

---

??? question "Pourquoi ne pas conserver DQN ?"

```
DQN fonctionne correctement, mais PPO s'est montré plus robuste et plus performant sur cet environnement. Le choix du modèle final repose donc sur les résultats expérimentaux et non sur un choix théorique.
```

---

??? question "Pourquoi utiliser la récompense moyenne plutôt que le meilleur épisode ?"

```
Un épisode exceptionnel peut être dû au hasard. La récompense moyenne sur un grand nombre d'épisodes reflète beaucoup mieux la qualité réelle de la politique apprise.
```

---

## Conclusion

La comparaison expérimentale montre que les deux algorithmes sont capables d'apprendre à résoudre LunarLander-v3.

Cependant, **PPO** présente une meilleure stabilité et une récompense moyenne supérieure, ce qui justifie son choix comme modèle final dans ce projet.

Le chapitre suivant présentera l'architecture logicielle développée autour du modèle, incluant l'API FastAPI, les services de simulation et le tableau de bord Streamlit.
