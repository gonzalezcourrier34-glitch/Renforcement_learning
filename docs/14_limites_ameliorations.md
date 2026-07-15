# Limites et pistes d’amélioration

> Identifier les limites actuelles du projet et proposer des évolutions réalistes, techniquement justifiées et cohérentes avec le périmètre initial.

---

# Pourquoi présenter les limites ?

Une soutenance technique ne consiste pas uniquement à montrer ce qui fonctionne.

Il est également important de démontrer que l’on sait :

- prendre du recul sur ses résultats ;
- identifier les faiblesses d’une solution ;
- distinguer un prototype d’une application de production ;
- proposer des améliorations pertinentes.

Reconnaître les limites du projet ne diminue pas sa qualité.

Au contraire, cela montre une capacité d’analyse et une compréhension réaliste des choix réalisés.

---

# Une solution adaptée au périmètre pédagogique

Le projet répond à un objectif précis :

> entraîner, comparer et déployer deux agents de Reinforcement Learning sur LunarLander-v3.

Les choix réalisés sont donc adaptés à :

- un environnement local ;
- un nombre limité d’utilisateurs ;
- une démonstration technique ;
- un modèle unique ;
- un volume réduit de simulations.

L’architecture actuelle est cohérente avec ce périmètre.

Elle ne constitue cependant pas encore une solution complète de production.

---

# Limites liées à l’environnement

## Un environnement simulé

LunarLander-v3 est un environnement entièrement simulé.

La physique, les observations et les récompenses sont définies par Gymnasium.

L’agent apprend donc à résoudre un problème parfaitement encadré.

Cette situation est différente d’un système réel, dans lequel il faudrait gérer :

- le bruit des capteurs ;
- les erreurs de mesure ;
- les délais de communication ;
- les pannes matérielles ;
- les événements imprévus.

---

## Conséquence

Les bonnes performances obtenues sur LunarLander ne garantissent pas qu’un agent fonctionnerait immédiatement dans un environnement réel.

Une phase supplémentaire de validation serait nécessaire.

---

## Amélioration possible

Une première évolution consisterait à introduire volontairement des perturbations dans l’environnement :

- bruit sur les observations ;
- variation de la gravité ;
- modification de la puissance des moteurs ;
- délais dans l’exécution des actions ;
- positions initiales plus variées.

Cette méthode est appelée **Domain Randomization**.

Elle permet d’entraîner un agent plus robuste face aux variations.

---

# Limites liées à la fonction de récompense

La stratégie apprise dépend directement de la fonction de récompense définie par l’environnement.

L’agent ne comprend pas réellement la notion d’atterrissage.

Il apprend uniquement à maximiser un score.

Une récompense mal conçue peut conduire à un comportement inattendu.

---

## Exemple

Un agent pourrait découvrir une stratégie qui maximise la récompense sans correspondre exactement au comportement souhaité.

Ce phénomène est parfois appelé :

> Reward Hacking.

---

## Amélioration possible

Il serait possible de modifier la fonction de récompense afin de mieux contrôler les comportements recherchés.

Par exemple :

- renforcer la pénalité associée au carburant ;
- favoriser davantage la stabilité ;
- pénaliser les oscillations ;
- encourager un atterrissage plus rapide ;
- distinguer un atterrissage réussi d’un simple contact avec le sol.

Cette approche est appelée **Reward Shaping**.

---

# Limites de la comparaison DQN et PPO

Le projet compare deux algorithmes importants :

- DQN ;
- PPO.

Cette comparaison permet d’étudier deux familles différentes du Reinforcement Learning.

Elle ne couvre cependant pas l’ensemble des algorithmes disponibles.

---

## Pourquoi cette limite est acceptable

Le but du projet n’était pas de tester tous les algorithmes existants.

L’objectif était de comparer deux approches représentatives :

| Algorithme | Famille |
|---|---|
| DQN | Value-Based |
| PPO | Policy-Based / Actor-Critic |

Le périmètre reste donc cohérent.

---

## Amélioration possible

D’autres algorithmes pourraient être ajoutés.

### A2C

A2C est un algorithme Actor-Critic plus simple que PPO.

Il permettrait de comparer deux méthodes proches mais possédant des mécanismes d’optimisation différents.

### Double DQN

Double DQN réduit la surestimation des Q-values.

Il pourrait améliorer la stabilité du modèle DQN.

### Dueling DQN

Dueling DQN sépare :

- la valeur de l’état ;
- l’avantage de chaque action.

Cette architecture peut améliorer l’apprentissage dans les situations où plusieurs actions sont proches.

### Rainbow DQN

Rainbow combine plusieurs améliorations de DQN :

- Double DQN ;
- Dueling Network ;
- Prioritized Replay Buffer ;
- distributional learning ;
- exploration bruitée.

Il constitue une évolution plus avancée du DQN classique.

---

# Limites du réglage des hyperparamètres

Les hyperparamètres ont été choisis à partir :

- de valeurs recommandées ;
- de plusieurs essais ;
- de l’observation des performances.

Cette démarche est pertinente dans un projet pédagogique.

Elle reste cependant principalement expérimentale.

---

## Limite

Les valeurs testées ne couvrent pas toutes les combinaisons possibles.

Il est donc possible qu’une configuration encore meilleure existe.

---

## Amélioration possible

Une recherche automatique pourrait être mise en place avec :

- Optuna ;
- Grid Search ;
- Random Search ;
- Bayesian Optimization.

---

## Exemple de paramètres à optimiser

Pour DQN :

- learning rate ;
- buffer size ;
- batch size ;
- gamma ;
- target update interval ;
- exploration fraction.

Pour PPO :

- learning rate ;
- n_steps ;
- batch size ;
- gamma ;
- gae_lambda ;
- clip range ;
- entropy coefficient.

---

# Limites de la reproductibilité

Le Reinforcement Learning contient une part importante d’aléatoire.

Deux entraînements utilisant les mêmes hyperparamètres peuvent produire des performances différentes.

Cette variation provient notamment :

- de l’initialisation des poids ;
- des conditions initiales de l’environnement ;
- de l’exploration ;
- de l’échantillonnage des mini-batchs.

---

## Amélioration possible

Pour obtenir une comparaison plus robuste, chaque configuration pourrait être entraînée avec plusieurs graines aléatoires.

Par exemple :

```text
Seed 1
Seed 2
Seed 3
Seed 4
Seed 5
```

Les performances finales seraient ensuite présentées sous la forme :

\[
moyenne \pm écart\text{-}type
\]

Cette méthode permettrait de vérifier que les résultats ne dépendent pas d’un entraînement particulièrement favorable.

---

# Limites de l’évaluation

Les modèles ont été évalués sur plusieurs épisodes afin de limiter l’influence du hasard.

Cette méthode fournit une bonne estimation des performances.

Elle pourrait néanmoins être enrichie.

---

## Indicateurs supplémentaires

Au-delà de la récompense moyenne, il serait possible de suivre :

- la médiane des récompenses ;
- l’écart-type ;
- le taux de réussite ;
- le taux de crash ;
- la consommation moyenne de carburant ;
- la durée moyenne d’un épisode ;
- le nombre moyen d’actions par type ;
- la vitesse au moment du contact.

---

## Pourquoi ajouter ces métriques ?

Deux modèles peuvent avoir la même récompense moyenne mais des comportements très différents.

Par exemple :

- un modèle peut réussir presque tous ses épisodes avec un score moyen ;
- un autre peut alterner entre d’excellents atterrissages et des crashs.

La récompense moyenne seule ne permet pas toujours de distinguer ces situations.

---

# Limites du monitoring

Le monitoring actuel conserve les résultats des simulations dans la mémoire de l’application.

Cette solution est simple et suffisante pour une démonstration locale.

---

## Limite

Les données sont perdues lorsque l’application redémarre.

De plus, le stockage en mémoire devient moins adapté si le nombre de simulations augmente fortement.

---

## Amélioration possible

Une base de données pourrait être ajoutée.

Par exemple :

- SQLite pour une version légère ;
- PostgreSQL pour une solution plus robuste.

---

## Données possibles

Une table `episodes` pourrait contenir :

| Champ | Description |
|---|---|
| `episode_id` | Identifiant de l’épisode |
| `created_at` | Date de la simulation |
| `model_version` | Version du modèle |
| `total_reward` | Récompense totale |
| `n_steps` | Nombre d’étapes |
| `success` | Réussite ou échec |
| `video_path` | Chemin vers la vidéo |

Cela permettrait de conserver un historique durable.

---

# Limites liées au modèle

Le projet utilise un seul modèle sélectionné comme meilleur modèle.

Cette approche simplifie le déploiement.

Elle limite cependant la gestion du cycle de vie du modèle.

---

## Limite

Le modèle n’est pas associé à une version explicite.

Il est donc plus difficile de comparer plusieurs générations du modèle ou de revenir facilement à une version précédente.

---

## Amélioration possible

Un système de versionnement pourrait être mis en place.

```text
artefacts/

└── models/

    ├── ppo_v1.zip

    ├── ppo_v2.zip

    ├── dqn_v1.zip

    └── metadata.json
```

Le fichier de métadonnées pourrait contenir :

- l’algorithme ;
- la date d’entraînement ;
- les hyperparamètres ;
- les performances ;
- la graine aléatoire ;
- la version de Gymnasium ;
- la version de Stable Baselines3.

---

# Limites de l’API

FastAPI permet d’exposer les fonctionnalités du projet de manière claire et modulaire.

L’API actuelle reste cependant conçue pour une utilisation locale.

---

## Limites actuelles

- absence d’authentification ;
- absence de limitation du nombre de requêtes ;
- absence de gestion multi-utilisateur avancée ;
- traitement synchrone des simulations ;
- faible gestion de la concurrence ;
- absence de cache.

---

## Améliorations possibles

Pour une utilisation en production, il serait possible d’ajouter :

- authentification par clé API ou JWT ;
- limitation du débit ;
- traitement asynchrone ;
- file de tâches avec Celery ou RQ ;
- cache Redis ;
- journalisation centralisée ;
- suivi des erreurs.

---

# Limites du Dashboard

Streamlit est particulièrement adapté aux démonstrations et aux applications de Data Science.

Il permet de développer rapidement une interface fonctionnelle.

---

## Limites

Pour une application grand public, Streamlit offre moins de contrôle qu’un frontend développé avec :

- React ;
- Vue ;
- Angular.

La personnalisation de l’interface et la gestion complexe des états sont plus limitées.

---

## Amélioration possible

FastAPI pourrait être conservé comme backend tandis qu’un frontend dédié remplacerait Streamlit.

```text
React
   ↓
FastAPI
   ↓
Services
   ↓
Modèle PPO
```

L’API actuelle permet déjà cette évolution sans modifier la logique métier.

---

# Limites du déploiement

L’application est actuellement prévue pour une exécution locale.

Les différents composants sont démarrés séparément.

---

## Amélioration possible : Docker

La conteneurisation permettrait de regrouper :

- FastAPI ;
- Streamlit ;
- les dépendances ;
- le modèle ;
- les ressources statiques.

---

## Exemple d’architecture

```mermaid
flowchart LR

U[Utilisateur] --> UI[Conteneur Streamlit]
UI --> API[Conteneur FastAPI]
API --> MODEL[Volume modèles]
API --> DB[(PostgreSQL)]
```

Docker simplifierait :

- l’installation ;
- la reproductibilité ;
- le déploiement ;
- l’isolation des dépendances.

---

# Limites des tests

L’architecture modulaire facilite les tests, mais le projet pourrait être renforcé par une suite de tests automatisés.

---

## Tests unitaires possibles

### Prediction Service

Vérifier :

- que l’observation possède huit valeurs ;
- que l’action renvoyée appartient à `{0, 1, 2, 3}` ;
- qu’une erreur est levée lorsque le modèle est absent.

### Simulation Service

Vérifier :

- que l’environnement est correctement fermé ;
- que la récompense totale est calculée ;
- que la limite du nombre d’étapes est respectée ;
- qu’une vidéo est créée lorsque des frames sont disponibles.

### Monitoring Service

Vérifier :

- l’enregistrement d’un épisode ;
- le calcul des statistiques ;
- la gestion d’un historique vide.

### API

Vérifier :

- les codes HTTP ;
- la validation Pydantic ;
- le format des réponses.

---

# Limites du traitement des erreurs

Le projet gère plusieurs erreurs possibles, notamment :

- modèle introuvable ;
- environnement impossible à créer ;
- vidéo impossible à générer ;
- API indisponible ;
- données invalides.

Cette gestion peut encore être renforcée.

---

## Améliorations possibles

- exceptions métier personnalisées ;
- messages d’erreur homogènes ;
- logs structurés ;
- identifiants de requêtes ;
- mécanisme de reprise ;
- page d’erreur claire dans Streamlit.

---

# Limites liées aux performances

Pour LunarLander, une exécution CPU reste suffisante.

Le réseau utilisé est relativement petit et l’environnement n’est pas très lourd.

---

## Amélioration possible

Pour des environnements plus complexes, plusieurs solutions pourraient être envisagées :

- entraînement sur GPU ;
- plusieurs environnements parallèles ;
- Vectorized Environments ;
- entraînement distribué ;
- optimisation des opérations de rendu ;
- désactivation du rendu pendant l’entraînement.

---

# Environnements parallèles

PPO peut collecter des expériences depuis plusieurs environnements simultanément.

```mermaid
flowchart LR

E1[Env 1] --> PPO
E2[Env 2] --> PPO
E3[Env 3] --> PPO
E4[Env 4] --> PPO
```

Cette approche permet :

- d’obtenir des expériences plus variées ;
- d’accélérer la collecte ;
- de réduire la corrélation des trajectoires.

Elle serait particulièrement pertinente pour prolonger le projet.

---

# Curriculum Learning

Une autre amélioration possible consiste à faire progresser la difficulté de l’environnement.

Par exemple :

```text
Étape 1
Faible vitesse initiale

↓

Étape 2
Inclinaison plus importante

↓

Étape 3
Vent ou perturbations

↓

Étape 4
Conditions complètes
```

L’agent commence par apprendre sur un problème simple, puis la difficulté augmente progressivement.

Cette méthode est appelée **Curriculum Learning**.

---

# Actions continues

LunarLander existe également dans une version avec espace d’actions continu.

Dans ce cas, l’agent ne choisit plus simplement un moteur.

Il contrôle directement l’intensité de la poussée.

```text
Moteur principal = 0,63
Moteur latéral = -0,21
```

---

## Intérêt

Cette version se rapproche davantage d’un véritable problème de contrôle.

Elle permettrait de tester des algorithmes comme :

- SAC ;
- TD3 ;
- PPO continu.

---

# Explicabilité du modèle

Le réseau de neurones décide d’une action à partir de huit observations.

Cependant, il reste difficile d’expliquer précisément pourquoi une action a été choisie.

---

## Amélioration possible

Une interface d’analyse pourrait afficher :

- l’évolution des observations ;
- la probabilité de chaque action pour PPO ;
- les Q-values pour DQN ;
- les moments où la politique hésite ;
- l’importance approximative des variables.

Cela faciliterait l’interprétation du comportement de l’agent.

---

# Suivi avec TensorBoard

Stable Baselines3 peut enregistrer des métriques dans TensorBoard.

Cela permettrait de suivre :

- la récompense moyenne ;
- la longueur des épisodes ;
- la loss ;
- le taux d’exploration ;
- l’entropie ;
- la valeur estimée ;
- la fraction de clipping de PPO.

---

## Intérêt

TensorBoard permettrait d’identifier plus facilement :

- les périodes d’instabilité ;
- la convergence ;
- les plateaux ;
- les réglages inefficaces.

---

# Priorisation des améliorations

Toutes les améliorations ne possèdent pas la même priorité.

## Court terme

- ajouter des tests automatisés ;
- persister le monitoring ;
- améliorer les logs ;
- versionner les modèles ;
- exécuter plusieurs graines aléatoires.

## Moyen terme

- Dockeriser l’application ;
- automatiser la recherche d’hyperparamètres ;
- ajouter TensorBoard ;
- entraîner avec plusieurs environnements.

## Long terme

- passer à LunarLander continu ;
- tester SAC ou TD3 ;
- ajouter du Curriculum Learning ;
- déployer l’application dans le cloud ;
- introduire des perturbations pour améliorer la robustesse.

---

# Ce que je dirais au jury

> Le projet atteint son objectif pédagogique : comparer DQN et PPO, sélectionner le meilleur modèle et l’intégrer dans une application modulaire. Les principales limites concernent la persistance du monitoring, la recherche des hyperparamètres, la reproductibilité sur plusieurs graines et le caractère local du déploiement. Avec davantage de temps, je prioriserais les tests automatisés, le stockage persistant, le versionnement des modèles et une évaluation plus robuste.

---

# À retenir

!!! success "Points clés"

    - Les résultats sont valables dans le contexte de LunarLander-v3.
    - Les performances peuvent varier selon les graines et les hyperparamètres.
    - Le monitoring actuel est adapté à une démonstration locale mais n’est pas persistant.
    - L’API et le Dashboard constituent une base modulaire, mais plusieurs éléments seraient nécessaires pour une production réelle.
    - Les améliorations les plus pertinentes sont les tests, la persistance, le versionnement des modèles et une évaluation multi-seeds.
    - Des variantes avancées de DQN et d’autres algorithmes pourraient prolonger la comparaison.

---

# Questions du jury

??? question "Quelle est la principale limite de votre projet ?"

    Les résultats sont obtenus dans un environnement simulé et contrôlé. Ils démontrent la pertinence de l’approche, mais ne garantissent pas un transfert direct vers un système réel soumis au bruit et aux imprévus.

---

??? question "Que feriez-vous avec une semaine supplémentaire ?"

    Je commencerais par ajouter des tests automatisés, persister le monitoring dans une base de données, versionner les modèles et répéter les entraînements avec plusieurs graines aléatoires afin de renforcer la fiabilité de la comparaison.

---

??? question "Pourquoi ne pas avoir testé davantage d’algorithmes ?"

    Le périmètre du projet consistait à comparer deux familles représentatives : une méthode Value-Based avec DQN et une méthode Policy-Based Actor-Critic avec PPO. Ajouter trop d’algorithmes aurait réduit le temps disponible pour comprendre, optimiser et intégrer correctement ces deux approches.

---

??? question "Votre application est-elle prête pour la production ?"

    Elle possède une architecture modulaire constituant une bonne base, mais une mise en production nécessiterait notamment une base persistante, une authentification, des tests automatisés, une journalisation centralisée, une conteneurisation et une gestion renforcée des erreurs.

---

??? question "Comment amélioreriez-vous DQN ?"

    Je testerais en priorité Double DQN pour limiter la surestimation des Q-values, Dueling DQN pour mieux séparer la valeur des états et l’avantage des actions, puis Prioritized Experience Replay pour apprendre davantage des transitions les plus informatives.

---

??? question "Comment rendre l’évaluation plus fiable ?"

    J’entraînerais chaque configuration avec plusieurs graines aléatoires et je présenterais la moyenne, l’écart-type, le taux de réussite et la distribution des récompenses sur plusieurs séries d’épisodes.

---

??? question "Pourquoi ne pas utiliser directement un environnement continu ?"

    La version discrète est adaptée à DQN et permet une comparaison claire avec PPO. Une version continue constituerait une extension intéressante, mais elle nécessiterait d’utiliser d’autres algorithmes comme SAC ou TD3.

---

# Conclusion

Le projet répond à ses objectifs :

- comprendre les principes du Reinforcement Learning ;
- comparer DQN et PPO ;
- sélectionner un modèle ;
- intégrer ce modèle dans une application ;
- mettre en place un suivi des simulations.

Ses limites sont principalement liées au périmètre pédagogique et à l’exécution locale.

Elles ne remettent pas en cause la solution proposée, mais indiquent les étapes nécessaires pour passer :

```text
d’un prototype fonctionnel
            ↓
à une application robuste
            ↓
puis à une solution de production
```

Cette capacité à identifier les limites et à prioriser les évolutions constitue une partie essentielle de la démarche d’ingénierie.