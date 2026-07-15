from unittest.mock import MagicMock, patch

import numpy as np

from services.simulation_services import SimulationService


@patch("services.simulation_services.monitoring_service")
@patch("services.simulation_services.imageio.mimsave")
@patch("services.simulation_services.prediction_service")
@patch("services.simulation_services.gym.make")
def test_run_episode_success(
    mock_gym_make,
    mock_prediction_service,
    mock_mimsave,
    mock_monitoring_service
):
    service = SimulationService()

    mock_env = MagicMock()
    mock_gym_make.return_value = mock_env

    mock_env.reset.return_value = (
        np.array([0.0, 1.0, 0.1, -0.1, 0.0, 0.0, 0.0, 0.0]),
        {}
    )

    mock_env.render.return_value = np.zeros(
        (100, 100, 3),
        dtype=np.uint8
    )

    mock_env.action_space.contains.return_value = True

    mock_env.step.side_effect = [
        (
            np.array([0.1, 0.9, 0.1, -0.2, 0.0, 0.0, 0.0, 0.0]),
            100.0,
            False,
            False,
            {}
        ),
        (
            np.array([0.2, 0.8, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0]),
            120.0,
            True,
            False,
            {}
        )
    ]

    mock_prediction_service.predict_action.side_effect = [2, 0]

    result = service.run_episode(seed=42)

    assert result["total_reward"] == 220.0
    assert result["n_steps"] == 2
    assert result["success"] is True
    assert len(result["history"]) == 2

    assert result["history"][0]["step"] == 0
    assert result["history"][0]["action"] == 2
    assert result["history"][0]["reward"] == 100.0
    assert result["history"][0]["done"] is False

    assert result["history"][1]["step"] == 1
    assert result["history"][1]["action"] == 0
    assert result["history"][1]["done"] is True

    assert (
        result["animation_url"]
        == "http://127.0.0.1:8000/static/last_simulation.gif"
    )

    mock_gym_make.assert_called_once_with(
        "LunarLander-v3",
        render_mode="rgb_array"
    )

    mock_env.reset.assert_called_once_with(seed=42)
    mock_prediction_service.predict_action.assert_called()
    mock_mimsave.assert_called_once()
    mock_monitoring_service.save_simulation.assert_called_once_with(result)
    mock_env.close.assert_called_once()


@patch("services.simulation_services.monitoring_service")
@patch("services.simulation_services.imageio.mimsave")
@patch("services.simulation_services.prediction_service")
@patch("services.simulation_services.gym.make")
def test_run_episode_invalid_action(
    mock_gym_make,
    mock_prediction_service,
    mock_mimsave,
    mock_monitoring_service
):
    service = SimulationService()

    mock_env = MagicMock()
    mock_gym_make.return_value = mock_env

    mock_env.reset.return_value = (
        np.zeros(8),
        {}
    )

    mock_env.render.return_value = np.zeros(
        (20, 20, 3),
        dtype=np.uint8
    )

    mock_prediction_service.predict_action.return_value = 99
    mock_env.action_space.contains.return_value = False

    mock_env.step.return_value = (
        np.zeros(8),
        10.0,
        True,
        False,
        {}
    )

    result = service.run_episode()

    assert result["n_steps"] == 1
    assert result["history"][0]["action"] == 0

    mock_env.step.assert_called_once_with(0)
    mock_monitoring_service.save_simulation.assert_called_once()
    mock_mimsave.assert_called_once()
    mock_env.close.assert_called_once()


@patch("services.simulation_services.monitoring_service")
@patch("services.simulation_services.imageio.mimsave")
@patch("services.simulation_services.prediction_service")
@patch("services.simulation_services.gym.make")
def test_run_episode_without_frames(
    mock_gym_make,
    mock_prediction_service,
    mock_mimsave,
    mock_monitoring_service
):
    service = SimulationService()

    mock_env = MagicMock()
    mock_gym_make.return_value = mock_env

    mock_env.reset.return_value = (
        np.zeros(8),
        {}
    )

    mock_env.render.return_value = None
    mock_env.action_space.contains.return_value = True
    mock_prediction_service.predict_action.return_value = 0

    mock_env.step.return_value = (
        np.zeros(8),
        5.0,
        True,
        False,
        {}
    )

    result = service.run_episode()

    assert result["total_reward"] == 5.0
    assert result["n_steps"] == 1
    assert result["success"] is False

    mock_mimsave.assert_not_called()
    mock_monitoring_service.save_simulation.assert_called_once_with(result)
    mock_env.close.assert_called_once()


@patch("services.simulation_services.gym.make")
def test_run_episode_error(mock_gym_make):
    service = SimulationService()

    mock_gym_make.side_effect = RuntimeError(
        "Environnement indisponible"
    )

    result = service.run_episode()

    assert result == {
        "total_reward": 0.0,
        "n_steps": 0,
        "success": False,
        "history": [],
        "error": "Environnement indisponible"
    }


@patch("services.simulation_services.monitoring_service")
@patch("services.simulation_services.imageio.mimsave")
@patch("services.simulation_services.prediction_service")
@patch("services.simulation_services.gym.make")
def test_environment_is_closed_after_step_error(
    mock_gym_make,
    mock_prediction_service,
    mock_mimsave,
    mock_monitoring_service
):
    service = SimulationService()

    mock_env = MagicMock()
    mock_gym_make.return_value = mock_env

    mock_env.reset.return_value = (
        np.zeros(8),
        {}
    )

    mock_env.render.return_value = None
    mock_env.action_space.contains.return_value = True
    mock_prediction_service.predict_action.return_value = 0

    mock_env.step.side_effect = RuntimeError(
        "Erreur pendant le step"
    )

    result = service.run_episode()

    assert result["total_reward"] == 0.0
    assert result["n_steps"] == 0
    assert result["success"] is False
    assert result["history"] == []
    assert result["error"] == "Erreur pendant le step"

    mock_mimsave.assert_not_called()
    mock_monitoring_service.save_simulation.assert_not_called()
    mock_env.close.assert_called_once()