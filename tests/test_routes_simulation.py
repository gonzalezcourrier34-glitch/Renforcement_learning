from unittest.mock import patch

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


@patch("api.routes_simulation.simulation_service")
def test_start_simulation(mock_service):
    mock_service.run_episode.return_value = {
        "total_reward": 250.5,
        "n_steps": 320,
        "success": True,
        "history": []
    }

    response = client.post("/simulation/start")

    assert response.status_code == 200
    assert response.json() == {
        "total_reward": 250.5,
        "n_steps": 320,
        "success": True,
        "history": []
    }

    mock_service.run_episode.assert_called_once()


@patch("api.routes_simulation.simulation_service")
def test_simulation_status(mock_service):
    mock_service.get_status.return_value = {
        "running": False
    }

    response = client.get("/simulation/status")

    assert response.status_code == 200
    assert response.json() == {
        "running": False
    }

    mock_service.get_status.assert_called_once()


@patch("api.routes_simulation.simulation_service")
def test_next_step(mock_service):
    mock_service.next_step.return_value = {
        "step": 42,
        "done": False
    }

    response = client.get("/simulation/step")

    assert response.status_code == 200
    assert response.json() == {
        "step": 42,
        "done": False
    }

    mock_service.next_step.assert_called_once()