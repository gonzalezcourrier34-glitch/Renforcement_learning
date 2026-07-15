from pathlib import Path
from unittest.mock import MagicMock, patch

import pandas as pd

from dashboard.dashboard_simulation import (
    display_success_message,
    safe_dataframe,
    simulation_tab,
)


class FakeContext:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False


def make_column():
    column = MagicMock()
    column.__enter__.return_value = column
    column.__exit__.return_value = False
    return column


def test_safe_dataframe_with_valid_data():
    data = [
        {"step": 0, "reward": 1.0},
        {"step": 1, "reward": 2.0},
    ]

    dataframe = safe_dataframe(data)

    assert isinstance(dataframe, pd.DataFrame)
    assert len(dataframe) == 2
    assert list(dataframe.columns) == [
        "step",
        "reward",
    ]


def test_safe_dataframe_with_none():
    dataframe = safe_dataframe(None)

    assert isinstance(dataframe, pd.DataFrame)
    assert dataframe.empty


@patch("dashboard.dashboard_simulation.st")
def test_safe_dataframe_with_invalid_data(mock_streamlit):
    invalid_data = {
        "step": [1, 2],
        "reward": [3],
    }

    dataframe = safe_dataframe(invalid_data)

    assert dataframe.empty
    mock_streamlit.error.assert_called_once()


@patch("dashboard.dashboard_simulation.st")
def test_display_success_message_success(mock_streamlit):
    display_success_message(True)

    mock_streamlit.markdown.assert_called_once()
    mock_streamlit.balloons.assert_called_once()
    mock_streamlit.warning.assert_not_called()


@patch("dashboard.dashboard_simulation.st")
def test_display_success_message_failure(mock_streamlit):
    display_success_message(False)

    mock_streamlit.warning.assert_called_once_with(
        "Atterrissage non réussi pour cette simulation."
    )

    mock_streamlit.markdown.assert_not_called()
    mock_streamlit.balloons.assert_not_called()


@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_without_simulation(mock_streamlit):
    mock_streamlit.session_state = {}

    simulation_tab()

    mock_streamlit.info.assert_called_once_with(
        "Clique sur **START** pour lancer une simulation."
    )


@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_with_invalid_simulation(mock_streamlit):
    mock_streamlit.session_state = {
        "last_simulation": ["invalid"]
    }

    simulation_tab()

    mock_streamlit.error.assert_called_once_with(
        "Données de simulation invalides."
    )


@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_with_empty_history(mock_streamlit):
    mock_streamlit.session_state = {
        "last_simulation": {
            "total_reward": 0.0,
            "n_steps": 0,
            "success": False,
            "history": [],
        }
    }

    simulation_tab()

    mock_streamlit.info.assert_called_once_with(
        "Aucun historique disponible pour cette simulation."
    )


@patch("dashboard.dashboard_simulation.time.sleep")
@patch("dashboard.dashboard_simulation.Path.exists")
@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_first_replay(
    mock_streamlit,
    mock_path_exists,
    mock_sleep,
):
    mock_path_exists.return_value = True

    mock_streamlit.session_state = {
        "last_simulation": {
            "total_reward": 220.0,
            "n_steps": 2,
            "success": True,
            "history": [
                {
                    "step": 0,
                    "action": 2,
                    "reward": 100.0,
                    "total_reward": 100.0,
                    "done": False,
                    "observation": [
                        0.0,
                        1.0,
                        0.1,
                        -0.2,
                        0.0,
                        0.01,
                        0.0,
                        0.0,
                    ],
                },
                {
                    "step": 1,
                    "action": 0,
                    "reward": 120.0,
                    "total_reward": 220.0,
                    "done": True,
                    "observation": [
                        0.0,
                        0.2,
                        0.0,
                        0.0,
                        0.0,
                        0.0,
                        1.0,
                        1.0,
                    ],
                },
            ],
        },
        "replay_done": False,
    }

    left_column = make_column()
    right_column = make_column()

    metric_columns = [
        MagicMock(),
        MagicMock(),
        MagicMock(),
    ]

    mock_streamlit.columns.side_effect = [
        (left_column, right_column),
        metric_columns,
    ]

    animation_placeholder = MagicMock()
    table_placeholder = MagicMock()
    status_placeholder = MagicMock()

    status_placeholder.__enter__.return_value = status_placeholder
    status_placeholder.__exit__.return_value = False

    mock_streamlit.empty.side_effect = [
        animation_placeholder,
        table_placeholder,
        status_placeholder,
    ]

    simulation_tab()

    animation_placeholder.image.assert_called_once()

    assert table_placeholder.dataframe.call_count == 2
    assert mock_sleep.call_count == 2

    assert mock_streamlit.session_state["replay_done"] is True

    mock_streamlit.markdown.assert_called_once()
    mock_streamlit.balloons.assert_called_once()

    metric_columns[0].metric.assert_called_once_with(
        "Récompense totale",
        "220.00",
    )

    metric_columns[1].metric.assert_called_once_with(
        "Nombre de steps",
        2,
    )

    metric_columns[2].metric.assert_called_once_with(
        "Succès",
        "Oui",
    )

    mock_streamlit.dataframe.assert_called_once()


@patch("dashboard.dashboard_simulation.Path.exists")
@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_replay_already_done(
    mock_streamlit,
    mock_path_exists,
):
    mock_path_exists.return_value = False

    mock_streamlit.session_state = {
        "last_simulation": {
            "total_reward": 50.0,
            "n_steps": 1,
            "success": False,
            "history": [
                {
                    "step": 0,
                    "action": 1,
                    "reward": 50.0,
                    "total_reward": 50.0,
                    "done": True,
                    "observation": [
                        0.0,
                        0.5,
                        0.0,
                        -0.1,
                        0.0,
                        0.0,
                        1.0,
                        1.0,
                    ],
                }
            ],
        },
        "replay_done": True,
    }

    left_column = make_column()
    right_column = make_column()

    metric_columns = [
        MagicMock(),
        MagicMock(),
        MagicMock(),
    ]

    mock_streamlit.columns.side_effect = [
        (left_column, right_column),
        metric_columns,
    ]

    animation_placeholder = MagicMock()
    table_placeholder = MagicMock()
    status_placeholder = MagicMock()

    mock_streamlit.empty.side_effect = [
        animation_placeholder,
        table_placeholder,
        status_placeholder,
    ]

    simulation_tab()

    animation_placeholder.warning.assert_called_once_with(
        "GIF introuvable."
    )

    table_placeholder.dataframe.assert_called_once()

    metric_columns[2].metric.assert_called_once_with(
        "Succès",
        "Non",
    )

    mock_streamlit.dataframe.assert_called_once()


@patch("dashboard.dashboard_simulation.Path.exists")
@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_without_observation_column(
    mock_streamlit,
    mock_path_exists,
):
    mock_path_exists.return_value = False

    mock_streamlit.session_state = {
        "last_simulation": {
            "total_reward": 10.0,
            "n_steps": 1,
            "success": False,
            "history": [
                {
                    "step": 0,
                    "action": 0,
                    "reward": 10.0,
                    "total_reward": 10.0,
                    "done": True,
                }
            ],
        },
        "replay_done": True,
    }

    mock_streamlit.columns.side_effect = [
        (
            make_column(),
            make_column(),
        ),
        [
            MagicMock(),
            MagicMock(),
            MagicMock(),
        ],
    ]

    mock_streamlit.empty.side_effect = [
        MagicMock(),
        MagicMock(),
        MagicMock(),
    ]

    simulation_tab()

    mock_streamlit.info.assert_called_with(
        "Aucune observation disponible."
    )


@patch("dashboard.dashboard_simulation.Path.exists")
@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_with_invalid_last_observation(
    mock_streamlit,
    mock_path_exists,
):
    mock_path_exists.return_value = False

    mock_streamlit.session_state = {
        "last_simulation": {
            "total_reward": 10.0,
            "n_steps": 1,
            "success": False,
            "history": [
                {
                    "step": 0,
                    "action": 0,
                    "reward": 10.0,
                    "total_reward": 10.0,
                    "done": True,
                    "observation": [],
                }
            ],
        },
        "replay_done": True,
    }

    mock_streamlit.columns.side_effect = [
        (
            make_column(),
            make_column(),
        ),
        [
            MagicMock(),
            MagicMock(),
            MagicMock(),
        ],
    ]

    mock_streamlit.empty.side_effect = [
        MagicMock(),
        MagicMock(),
        MagicMock(),
    ]

    simulation_tab()

    mock_streamlit.error.assert_called_once_with(
        "Erreur lors de l'affichage des observations : "
        "Observation vide ou invalide."
    )


@patch("dashboard.dashboard_simulation.Path.exists")
@patch("dashboard.dashboard_simulation.st")
def test_simulation_tab_displays_backend_error(
    mock_streamlit,
    mock_path_exists,
):
    mock_path_exists.return_value = False

    mock_streamlit.session_state = {
        "last_simulation": {
            "total_reward": 0.0,
            "n_steps": 1,
            "success": False,
            "error": "Erreur Gymnasium",
            "history": [
                {
                    "step": 0,
                    "action": 0,
                    "reward": 0.0,
                    "total_reward": 0.0,
                    "done": True,
                    "observation": [
                        0.0,
                        0.0,
                        0.0,
                        0.0,
                        0.0,
                        0.0,
                        0.0,
                        0.0,
                    ],
                }
            ],
        },
        "replay_done": True,
    }

    mock_streamlit.columns.side_effect = [
        (
            make_column(),
            make_column(),
        ),
        [
            MagicMock(),
            MagicMock(),
            MagicMock(),
        ],
    ]

    mock_streamlit.empty.side_effect = [
        MagicMock(),
        MagicMock(),
        MagicMock(),
    ]

    simulation_tab()

    mock_streamlit.warning.assert_called_once_with(
        "Erreur retournée par la simulation : Erreur Gymnasium"
    )