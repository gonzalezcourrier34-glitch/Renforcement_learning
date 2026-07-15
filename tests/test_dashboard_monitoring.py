from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from dashboard.dashboard_monitoring import (
    has_columns,
    monitoring_tab,
    safe_dataframe,
)


class FakeContext:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False


def make_columns(number):
    columns = []

    for _ in range(number):
        column = MagicMock()
        column.__enter__.return_value = column
        column.__exit__.return_value = False
        columns.append(column)

    return columns


def test_safe_dataframe_with_valid_data():
    data = [
        {"Step": 1, "Reward": 2.5},
        {"Step": 2, "Reward": 3.5},
    ]

    dataframe = safe_dataframe(data)

    assert isinstance(dataframe, pd.DataFrame)
    assert len(dataframe) == 2
    assert list(dataframe.columns) == ["Step", "Reward"]


def test_safe_dataframe_with_none():
    dataframe = safe_dataframe(None)

    assert isinstance(dataframe, pd.DataFrame)
    assert dataframe.empty


from unittest.mock import patch


@patch("dashboard.dashboard_monitoring.st")
def test_safe_dataframe_handles_conversion_error(mock_streamlit):
    invalid_data = {
        "column_a": [1, 2],
        "column_b": [3],
    }

    dataframe = safe_dataframe(invalid_data)

    assert dataframe.empty

    mock_streamlit.error.assert_called_once()

    error_message = mock_streamlit.error.call_args.args[0]

    assert error_message.startswith(
        "Erreur lors de la création du DataFrame :"
    )

def test_has_columns_returns_true():
    dataframe = pd.DataFrame(
        {
            "Step": [1],
            "Reward": [2.5],
        }
    )

    result = has_columns(
        dataframe,
        ["Step", "Reward"],
    )

    assert result is True


def test_has_columns_returns_false_when_column_is_missing():
    dataframe = pd.DataFrame(
        {
            "Step": [1],
        }
    )

    result = has_columns(
        dataframe,
        ["Step", "Reward"],
    )

    assert result is False


def test_has_columns_returns_false_for_empty_dataframe():
    dataframe = pd.DataFrame()

    result = has_columns(
        dataframe,
        ["Step"],
    )

    assert result is False


@patch("dashboard.dashboard_monitoring.APIClient")
@patch("dashboard.dashboard_monitoring.st")
def test_monitoring_tab_with_complete_data(
    mock_streamlit,
    mock_api_client_class,
):
    mock_api = MagicMock()
    mock_api_client_class.return_value = mock_api

    mock_api.get_summary.return_value = {
        "n_episodes": 3,
        "mean_reward": 120.456,
        "best_reward": 250.789,
        "success_rate": 0.666,
    }

    mock_api.get_actions.return_value = [
        {"Action_Label": "Nothing", "Count": 2},
        {"Action_Label": "Left", "Count": 1},
        {"Action_Label": "Main", "Count": 4},
        {"Action_Label": "Right", "Count": 3},
    ]

    mock_api.get_reward_curve.return_value = [
        {
            "Step": 1,
            "Total_Reward": 10.0,
        },
        {
            "Step": 2,
            "Total_Reward": 25.0,
        },
    ]

    mock_api.get_variables.return_value = [
        {
            "Step": 1,
            "Position_X": 0.1,
            "Position_Y": 0.8,
        }
    ]

    mock_api.get_angle_vs_action.return_value = [
        {
            "Step": 1,
            "Angle": 0.05,
        }
    ]

    mock_api.get_velocity_vs_engine.return_value = [
        {
            "Step": 1,
            "Velocity_Y": -0.2,
        }
    ]

    first_metrics = make_columns(4)
    actions_reward_columns = make_columns(2)
    variables_angle_columns = make_columns(2)
    velocity_columns = make_columns(2)

    mock_streamlit.columns.side_effect = [
        first_metrics,
        actions_reward_columns,
        variables_angle_columns,
        velocity_columns,
    ]

    monitoring_tab()

    first_metrics[0].metric.assert_called_once_with(
        "Episodes",
        3,
    )

    first_metrics[1].metric.assert_called_once_with(
        "Reward moyenne",
        120.46,
    )

    first_metrics[2].metric.assert_called_once_with(
        "Meilleure reward",
        250.79,
    )

    first_metrics[3].metric.assert_called_once_with(
        "Succès",
        "66.6%",
    )

    mock_streamlit.bar_chart.assert_called_once()
    mock_streamlit.line_chart.assert_called()
    mock_streamlit.dataframe.assert_called_once()
    mock_streamlit.scatter_chart.assert_called_once()

    mock_api.get_summary.assert_called_once()
    mock_api.get_actions.assert_called_once()
    mock_api.get_reward_curve.assert_called_once()
    mock_api.get_variables.assert_called_once()
    mock_api.get_angle_vs_action.assert_called_once()
    mock_api.get_velocity_vs_engine.assert_called_once()


@patch("dashboard.dashboard_monitoring.APIClient")
@patch("dashboard.dashboard_monitoring.st")
def test_monitoring_tab_with_empty_data(
    mock_streamlit,
    mock_api_client_class,
):
    mock_api = MagicMock()
    mock_api_client_class.return_value = mock_api

    mock_api.get_summary.return_value = {}
    mock_api.get_actions.return_value = []
    mock_api.get_reward_curve.return_value = []
    mock_api.get_variables.return_value = []
    mock_api.get_angle_vs_action.return_value = []
    mock_api.get_velocity_vs_engine.return_value = []

    mock_streamlit.columns.side_effect = [
        make_columns(4),
        make_columns(2),
        make_columns(2),
        make_columns(2),
    ]

    monitoring_tab()

    expected_messages = [
        "Aucune distribution d'action disponible.",
        "Aucune courbe de reward disponible.",
        "Aucune variable d'environnement disponible.",
        "Aucune donnée angle/action disponible.",
        "Aucune donnée de vitesse verticale disponible.",
    ]

    actual_messages = [
        call.args[0]
        for call in mock_streamlit.info.call_args_list
    ]

    for message in expected_messages:
        assert message in actual_messages

    mock_streamlit.bar_chart.assert_not_called()
    mock_streamlit.scatter_chart.assert_not_called()
    mock_streamlit.dataframe.assert_not_called()


@patch("dashboard.dashboard_monitoring.APIClient")
@patch("dashboard.dashboard_monitoring.st")
def test_monitoring_tab_with_invalid_summary(
    mock_streamlit,
    mock_api_client_class,
):
    mock_api = MagicMock()
    mock_api_client_class.return_value = mock_api

    mock_api.get_summary.return_value = ["invalid"]
    mock_api.get_actions.return_value = []
    mock_api.get_reward_curve.return_value = []
    mock_api.get_variables.return_value = []
    mock_api.get_angle_vs_action.return_value = []
    mock_api.get_velocity_vs_engine.return_value = []

    metrics_columns = make_columns(4)

    mock_streamlit.columns.side_effect = [
        metrics_columns,
        make_columns(2),
        make_columns(2),
        make_columns(2),
    ]

    monitoring_tab()

    metrics_columns[0].metric.assert_called_once_with(
        "Episodes",
        0,
    )

    metrics_columns[1].metric.assert_called_once_with(
        "Reward moyenne",
        0.0,
    )

    metrics_columns[2].metric.assert_called_once_with(
        "Meilleure reward",
        0.0,
    )

    metrics_columns[3].metric.assert_called_once_with(
        "Succès",
        "0.0%",
    )


@patch("dashboard.dashboard_monitoring.APIClient")
@patch("dashboard.dashboard_monitoring.st")
def test_monitoring_tab_handles_summary_error(
    mock_streamlit,
    mock_api_client_class,
):
    mock_api = MagicMock()
    mock_api_client_class.return_value = mock_api

    mock_api.get_summary.side_effect = RuntimeError(
        "API indisponible"
    )

    mock_api.get_actions.return_value = []
    mock_api.get_reward_curve.return_value = []
    mock_api.get_variables.return_value = []
    mock_api.get_angle_vs_action.return_value = []
    mock_api.get_velocity_vs_engine.return_value = []

    mock_streamlit.columns.side_effect = [
        make_columns(2),
        make_columns(2),
        make_columns(2),
    ]

    monitoring_tab()

    mock_streamlit.error.assert_any_call(
        "Erreur lors du chargement du résumé : API indisponible"
    )