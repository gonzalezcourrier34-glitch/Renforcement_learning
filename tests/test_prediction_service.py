from unittest.mock import MagicMock, patch

import numpy as np
import pytest

from services.prediction_services import PredictionService


@pytest.fixture
def service():
    return PredictionService()


@patch("services.prediction_services.model_loader")
def test_predict_success(mock_model_loader, service):
    mock_model = MagicMock()
    mock_model_loader.get_model.return_value = mock_model

    mock_model.predict.return_value = (
        np.array(2),
        None
    )

    observation = [
        0.0,
        1.0,
        0.1,
        -0.2,
        0.0,
        0.01,
        0.0,
        1.0
    ]

    result = service.predict(observation)

    assert result == {
        "action": 2
    }

    mock_model_loader.get_model.assert_called_once()
    mock_model.predict.assert_called_once()

    called_observation = mock_model.predict.call_args.args[0]
    called_deterministic = (
        mock_model.predict.call_args.kwargs["deterministic"]
    )

    assert isinstance(called_observation, np.ndarray)
    assert called_observation.dtype == np.float32

    np.testing.assert_allclose(
        called_observation,
        np.array(observation, dtype=np.float32)
    )

    assert called_deterministic is True

@patch("services.prediction_services.model_loader")
def test_predict_with_numpy_array(mock_model_loader, service):
    mock_model = MagicMock()
    mock_model_loader.get_model.return_value = mock_model

    mock_model.predict.return_value = (
        np.array(1),
        None
    )

    observation = np.array(
        [0.0, 1.0, 0.1, -0.2, 0.0, 0.01, 0.0, 1.0]
    )

    result = service.predict(observation)

    assert result["action"] == 1
    mock_model.predict.assert_called_once()


def test_predict_with_none(service):
    result = service.predict(None)

    assert result["action"] == 0
    assert result["error"] == "L'observation est vide."


def test_predict_with_empty_list(service):
    result = service.predict([])

    assert result["action"] == 0
    assert result["error"] == "L'observation est vide."


@patch("services.prediction_services.model_loader")
def test_predict_when_model_loading_fails(
    mock_model_loader,
    service
):
    mock_model_loader.get_model.side_effect = RuntimeError(
        "Modèle indisponible"
    )

    result = service.predict(
        [0.0, 1.0, 0.1, -0.2, 0.0, 0.01, 0.0, 1.0]
    )

    assert result == {
        "action": 0,
        "error": "Modèle indisponible"
    }


@patch("services.prediction_services.model_loader")
def test_predict_when_model_prediction_fails(
    mock_model_loader,
    service
):
    mock_model = MagicMock()
    mock_model_loader.get_model.return_value = mock_model

    mock_model.predict.side_effect = RuntimeError(
        "Erreur de prédiction"
    )

    result = service.predict(
        [0.0, 1.0, 0.1, -0.2, 0.0, 0.01, 0.0, 1.0]
    )

    assert result == {
        "action": 0,
        "error": "Erreur de prédiction"
    }


@patch("services.prediction_services.PredictionService.predict")
def test_predict_action(mock_predict, service):
    mock_predict.return_value = {
        "action": 3
    }

    result = service.predict_action(
        [0.0, 1.0, 0.1, -0.2, 0.0, 0.01, 0.0, 1.0]
    )

    assert result == 3

    mock_predict.assert_called_once_with(
        [0.0, 1.0, 0.1, -0.2, 0.0, 0.01, 0.0, 1.0]
    )


@patch("services.prediction_services.PredictionService.predict")
def test_predict_action_returns_default_action(
    mock_predict,
    service
):
    mock_predict.return_value = {
        "action": 0,
        "error": "Erreur"
    }

    result = service.predict_action([])

    assert result == 0