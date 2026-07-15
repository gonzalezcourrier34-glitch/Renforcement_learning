from fastapi.testclient import TestClient
from unittest.mock import patch

from main import app

client = TestClient(app)


@patch("api.routes_monitoring.monitoring_service")
def test_get_episodes(mock_service):
    mock_service.get_episodes.return_value = [{"episode_id": 1}]

    response = client.get("/monitoring/episodes")

    assert response.status_code == 200
    assert response.json() == [{"episode_id": 1}]
    mock_service.get_episodes.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_get_steps(mock_service):
    mock_service.get_steps.return_value = [{"step": 1}]

    response = client.get("/monitoring/steps")

    assert response.status_code == 200
    assert response.json() == [{"step": 1}]
    mock_service.get_steps.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_get_last_simulation(mock_service):
    mock_service.get_last_simulation.return_value = {
        "total_reward": 250
    }

    response = client.get("/monitoring/last-simulation")

    assert response.status_code == 200
    assert response.json() == {"total_reward": 250}
    mock_service.get_last_simulation.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_summary(mock_service):
    mock_service.get_summary.return_value = {
        "episodes": 5
    }

    response = client.get("/monitoring/summary")

    assert response.status_code == 200
    assert response.json() == {"episodes": 5}
    mock_service.get_summary.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_actions(mock_service):
    mock_service.get_action_distribution.return_value = {
        "Nothing": 15,
        "Left": 8
    }

    response = client.get("/monitoring/actions")

    assert response.status_code == 200
    assert response.json() == {
        "Nothing": 15,
        "Left": 8
    }
    mock_service.get_action_distribution.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_angle_action(mock_service):
    mock_service.get_angle_vs_action.return_value = [
        {"angle": 0.1, "action": "Main"}
    ]

    response = client.get("/monitoring/angle-action")

    assert response.status_code == 200
    assert response.json() == [
        {"angle": 0.1, "action": "Main"}
    ]
    mock_service.get_angle_vs_action.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_velocity_engine(mock_service):
    mock_service.get_velocity_vs_engine.return_value = [
        {"velocity": 2.5, "engine": "Main"}
    ]

    response = client.get("/monitoring/velocity-engine")

    assert response.status_code == 200
    assert response.json() == [
        {"velocity": 2.5, "engine": "Main"}
    ]
    mock_service.get_velocity_vs_engine.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_reward_curve(mock_service):
    mock_service.get_reward_curve.return_value = [
        {"step": 1, "reward": 0.5}
    ]

    response = client.get("/monitoring/reward-curve")

    assert response.status_code == 200
    assert response.json() == [
        {"step": 1, "reward": 0.5}
    ]
    mock_service.get_reward_curve.assert_called_once()


@patch("api.routes_monitoring.monitoring_service")
def test_variables(mock_service):
    mock_service.get_variables_table.return_value = [
        {"Position_X": 0.2}
    ]

    response = client.get("/monitoring/variables")

    assert response.status_code == 200
    assert response.json() == [
        {"Position_X": 0.2}
    ]
    mock_service.get_variables_table.assert_called_once()