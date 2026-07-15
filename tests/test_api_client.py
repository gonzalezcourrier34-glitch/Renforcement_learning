from unittest.mock import MagicMock, patch

from dashboard.api_client import APIClient


def test_get_success():
    client = APIClient()

    response = MagicMock()
    response.json.return_value = {"ok": True}

    with patch("dashboard.api_client.requests.get", return_value=response) as mock_get:
        result = client._get("/test")

    assert result == {"ok": True}

    mock_get.assert_called_once_with(
        "http://127.0.0.1:8000/test"
    )


def test_get_error():
    client = APIClient()

    with patch("dashboard.api_client.requests.get") as mock_get:
        mock_get.side_effect = Exception("Erreur")

        result = client._get("/test", {"default": True})

    assert result == {"default": True}


def test_post_success():
    client = APIClient()

    response = MagicMock()
    response.json.return_value = {"created": True}

    with patch("dashboard.api_client.requests.post", return_value=response) as mock_post:
        result = client._post("/test")

    assert result == {"created": True}

    mock_post.assert_called_once_with(
        "http://127.0.0.1:8000/test"
    )


def test_post_error():
    client = APIClient()

    with patch("dashboard.api_client.requests.post") as mock_post:
        mock_post.side_effect = Exception("Erreur")

        result = client._post("/test", {"default": True})

    assert result == {"default": True}


def test_start_simulation():
    client = APIClient()

    with patch.object(client, "_post", return_value={"ok": True}) as mock_post:
        result = client.start_simulation()

    assert result == {"ok": True}

    mock_post.assert_called_once_with(
        "/simulation/start",
        {}
    )


def test_get_summary():
    client = APIClient()

    with patch.object(client, "_get", return_value={"episodes": 5}) as mock_get:
        result = client.get_summary()

    assert result == {"episodes": 5}

    mock_get.assert_called_once_with(
        "/monitoring/summary",
        {}
    )


def test_get_actions():
    client = APIClient()

    with patch.object(client, "_get", return_value=[]) as mock_get:
        result = client.get_actions()

    assert result == []

    mock_get.assert_called_once_with(
        "/monitoring/actions",
        []
    )


def test_get_reward_curve():
    client = APIClient()

    with patch.object(client, "_get", return_value=[]) as mock_get:
        result = client.get_reward_curve()

    assert result == []

    mock_get.assert_called_once_with(
        "/monitoring/reward-curve",
        []
    )


def test_get_variables():
    client = APIClient()

    with patch.object(client, "_get", return_value=[]) as mock_get:
        result = client.get_variables()

    assert result == []

    mock_get.assert_called_once_with(
        "/monitoring/variables",
        []
    )


def test_get_angle_vs_action():
    client = APIClient()

    with patch.object(client, "_get", return_value=[]) as mock_get:
        result = client.get_angle_vs_action()

    assert result == []

    mock_get.assert_called_once_with(
        "/monitoring/angle-action",
        []
    )


def test_get_velocity_vs_engine():
    client = APIClient()

    with patch.object(client, "_get", return_value=[]) as mock_get:
        result = client.get_velocity_vs_engine()

    assert result == []

    mock_get.assert_called_once_with(
        "/monitoring/velocity-engine",
        []
    )