from unittest.mock import patch

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


@patch("api.routes_prediction.prediction_service")
def test_predict(mock_service):
    mock_service.predict.return_value = {
        "action": 2
    }

    payload = {
        "observation": [
            0.0,
            1.2,
            0.1,
            -0.2,
            0.0,
            0.01,
            0.0,
            0.0
        ]
    }

    response = client.post(
        "/prediction/",
        json=payload
    )

    assert response.status_code == 200
    assert response.json() == {
        "action": 2
    }

    mock_service.predict.assert_called_once()