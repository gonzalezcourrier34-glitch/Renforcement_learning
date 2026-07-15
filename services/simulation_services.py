"""
# Service de simulation Eagle-1

Ce module contient le service chargé d'exécuter une simulation complète
de l'environnement LunarLander.

## Rôle du module

Le service pilote l'ensemble d'un épisode de simulation :

- création de l'environnement Gymnasium ;
- prédiction des actions via le modèle PPO ;
- exécution de chaque étape ;
- enregistrement de l'historique ;
- génération d'une animation GIF ;
- sauvegarde des résultats dans le service de monitoring.

## Services utilisés

- `PredictionService` : prédit l'action à exécuter.
- `MonitoringService` : conserve les résultats de la simulation.

## Classe principale

- `SimulationService` : exécute un épisode complet de simulation.
"""

import gymnasium as gym
import imageio
from pathlib import Path

from services.prediction_services import prediction_service
from services.monitoring_services import monitoring_service


class SimulationService:
    """
    Service chargé d'exécuter une simulation LunarLander.

    Cette classe crée un environnement Gymnasium, interroge le modèle
    d'apprentissage par renforcement à chaque étape puis construit un
    historique complet de la mission.

    À la fin de l'épisode, une animation GIF est générée et les résultats
    sont enregistrés dans le service de monitoring.
    """

    def run_episode(self, seed: int | None = None):
        """
        Exécute un épisode complet de simulation.

        L'environnement LunarLander est créé, puis l'agent choisit une
        action à chaque étape jusqu'à la fin de l'épisode ou jusqu'au
        nombre maximal d'étapes autorisé.

        Parameters
        ----------
        seed : int | None, optional
            Graine utilisée pour rendre la simulation reproductible.

        Returns
        -------
        dict
            Résultat complet de la simulation contenant :

            - la récompense totale ;
            - le nombre de steps ;
            - le statut de réussite ;
            - l'historique complet ;
            - l'URL de l'animation GIF.
        """

        # L'environnement est initialisé à None afin de pouvoir
        # être fermé proprement dans le bloc finally.
        env = None

        # Nombre maximal d'étapes autorisées pour une simulation.
        max_steps = 1000

        try:
            # Création de l'environnement LunarLander.
            # Le mode rgb_array permet de récupérer les images destinées au GIF.
            env = gym.make("LunarLander-v3", render_mode="rgb_array")

            # Initialisation de l'environnement.
            observation, info = env.reset(seed=seed)

            # Images utilisées pour construire le GIF.
            frames = []

            # Historique complet de la simulation.
            history = []

            # Récompense cumulée.
            total_reward = 0.0

            # Indicateur de fin d'épisode.
            done = False

            # Compteur d'étapes.
            step = 0

            # Boucle principale de simulation.
            while not done and step < max_steps:

                # Une image est capturée une étape sur deux afin de réduire
                # la taille du GIF généré.
                if step % 2 == 0:
                    frame = env.render()

                    if frame is not None:
                        frames.append(frame)

                # Prédiction de l'action à partir de l'observation courante.
                action = prediction_service.predict_action(observation.tolist())

                # Sécurité : si l'action est invalide,
                # on exécute l'action "ne rien faire".
                if not env.action_space.contains(action):
                    action = 0

                # Exécution d'une étape dans l'environnement.
                next_observation, reward, terminated, truncated, info = env.step(action)

                # L'épisode est terminé si l'environnement est terminé
                # ou interrompu.
                done = terminated or truncated

                # Mise à jour de la récompense cumulée.
                total_reward += float(reward)

                # Sauvegarde des informations du step.
                history.append({
                    "step": int(step),
                    "observation": observation.tolist(),
                    "action": int(action),
                    "reward": float(reward),
                    "total_reward": float(total_reward),
                    "done": bool(done)
                })

                # Passage à l'observation suivante.
                observation = next_observation

                # Incrément du compteur.
                step += 1

            # -----------------------------------------------------------------
            # Génération de l'animation GIF
            # -----------------------------------------------------------------

            # Création du dossier de stockage si nécessaire.
            output_dir = Path("static")
            output_dir.mkdir(exist_ok=True)

            # Nom du GIF généré.
            gif_path = output_dir / "last_simulation.gif"

            # Création du GIF uniquement si des images ont été enregistrées.
            if frames:
                imageio.mimsave(gif_path, frames, fps=20)
                print("GIF créé :", gif_path.resolve())
            else:
                print("Aucune frame générée.")

            # -----------------------------------------------------------------
            # Construction du résultat
            # -----------------------------------------------------------------

            result = {
                "total_reward": float(total_reward),

                # Nombre total d'étapes exécutées.
                "n_steps": int(step),

                # Une récompense supérieure ou égale à 200 est considérée
                # comme un atterrissage réussi.
                "success": bool(total_reward >= 200),

                # Historique complet de la mission.
                "history": history,

                # URL du GIF utilisée par le frontend Streamlit.
                "animation_url": "http://127.0.0.1:8000/static/last_simulation.gif"
            }

            # Sauvegarde des résultats dans le service de monitoring.
            monitoring_service.save_simulation(result)

            return result

        except Exception as e:
            # Toute erreur est interceptée afin que l'API puisse retourner
            # une réponse cohérente au frontend.
            print(f"Erreur simulation : {e}")

            return {
                "total_reward": 0.0,
                "n_steps": 0,
                "success": False,
                "history": [],
                "error": str(e)
            }

        finally:
            # Fermeture systématique de l'environnement Gymnasium.
            # Cela libère les ressources mémoire utilisées par la simulation.
            if env is not None:
                env.close()


# =============================================================================
# Instance unique du service
# =============================================================================

# Cette instance est partagée par les routes FastAPI afin de lancer
# les simulations depuis n'importe quel endpoint.
simulation_service = SimulationService()