import runpy
import sys
from pathlib import Path
from unittest.mock import MagicMock


DASHBOARD_FILE = (
    Path(__file__).resolve().parents[1]
    / "dashboard"
    / "dashboard_main.py"
)


class FakeContext:
    """
    Faux gestionnaire de contexte pour remplacer :
    - st.sidebar
    - st.spinner(...)
    - les onglets Streamlit
    """

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False


def prepare_dashboard_mocks(
    monkeypatch,
    *,
    button_clicked=False,
    simulation_result=None
):
    """
    Prépare les faux modules utilisés par dashboard_main.py.
    """

    # ------------------------------------------------------------------
    # Faux module Streamlit
    # ------------------------------------------------------------------

    fake_streamlit = MagicMock()

    fake_streamlit.sidebar = FakeContext()
    fake_streamlit.spinner.return_value = FakeContext()
    fake_streamlit.tabs.return_value = (
        FakeContext(),
        FakeContext()
    )

    fake_streamlit.button.return_value = button_clicked
    fake_streamlit.session_state = {}

    # ------------------------------------------------------------------
    # Faux client API
    # ------------------------------------------------------------------

    fake_api_client_instance = MagicMock()
    fake_api_client_instance.start_simulation.return_value = (
        simulation_result
        if simulation_result is not None
        else {}
    )

    fake_api_client_class = MagicMock(
        return_value=fake_api_client_instance
    )

    fake_api_client_module = MagicMock()
    fake_api_client_module.APIClient = fake_api_client_class

    # ------------------------------------------------------------------
    # Faux modules des onglets
    # ------------------------------------------------------------------

    fake_simulation_module = MagicMock()
    fake_simulation_module.simulation_tab = MagicMock()

    fake_monitoring_module = MagicMock()
    fake_monitoring_module.monitoring_tab = MagicMock()

    # Injection des faux modules avant l'exécution du dashboard.
    monkeypatch.setitem(
        sys.modules,
        "streamlit",
        fake_streamlit
    )

    monkeypatch.setitem(
        sys.modules,
        "api_client",
        fake_api_client_module
    )

    monkeypatch.setitem(
        sys.modules,
        "dashboard_simulation",
        fake_simulation_module
    )

    monkeypatch.setitem(
        sys.modules,
        "dashboard_monitoring",
        fake_monitoring_module
    )

    return {
        "streamlit": fake_streamlit,
        "api_client": fake_api_client_instance,
        "simulation_tab": fake_simulation_module.simulation_tab,
        "monitoring_tab": fake_monitoring_module.monitoring_tab
    }


def test_dashboard_without_start_click(monkeypatch):
    mocks = prepare_dashboard_mocks(
        monkeypatch,
        button_clicked=False
    )

    runpy.run_path(
        str(DASHBOARD_FILE),
        run_name="__main__"
    )

    # La simulation ne doit pas être lancée.
    mocks["api_client"].start_simulation.assert_not_called()

    # Les deux onglets doivent être affichés.
    mocks["simulation_tab"].assert_called_once()
    mocks["monitoring_tab"].assert_called_once()

    # La configuration générale doit être exécutée.
    mocks["streamlit"].set_page_config.assert_called_once_with(
        page_title="Eagle-1 Mission",
        layout="wide"
    )


def test_dashboard_start_simulation(monkeypatch):
    expected_result = {
        "total_reward": 245.5,
        "n_steps": 320,
        "success": True,
        "history": []
    }

    mocks = prepare_dashboard_mocks(
        monkeypatch,
        button_clicked=True,
        simulation_result=expected_result
    )

    runpy.run_path(
        str(DASHBOARD_FILE),
        run_name="__main__"
    )

    mocks["api_client"].start_simulation.assert_called_once()

    assert (
        mocks["streamlit"]
        .session_state["last_simulation"]
        == expected_result
    )

    assert (
        mocks["streamlit"]
        .session_state["replay_done"]
        is False
    )

    mocks["streamlit"].error.assert_not_called()


def test_dashboard_invalid_api_response(monkeypatch):
    mocks = prepare_dashboard_mocks(
        monkeypatch,
        button_clicked=True,
        simulation_result=["réponse", "invalide"]
    )

    runpy.run_path(
        str(DASHBOARD_FILE),
        run_name="__main__"
    )

    mocks["api_client"].start_simulation.assert_called_once()

    mocks["streamlit"].error.assert_called_once_with(
        "Erreur simulation : Réponse API invalide."
    )

    assert (
        "last_simulation"
        not in mocks["streamlit"].session_state
    )


def test_dashboard_api_error(monkeypatch):
    mocks = prepare_dashboard_mocks(
        monkeypatch,
        button_clicked=True
    )

    mocks["api_client"].start_simulation.side_effect = (
        RuntimeError("API indisponible")
    )

    runpy.run_path(
        str(DASHBOARD_FILE),
        run_name="__main__"
    )

    mocks["streamlit"].error.assert_called_once_with(
        "Erreur simulation : API indisponible"
    )

    assert (
        "last_simulation"
        not in mocks["streamlit"].session_state
    )


def test_dashboard_displays_logo_when_file_exists(
    monkeypatch
):
    mocks = prepare_dashboard_mocks(
        monkeypatch,
        button_clicked=False
    )

    monkeypatch.setattr(
        Path,
        "exists",
        lambda self: True
    )

    runpy.run_path(
        str(DASHBOARD_FILE),
        run_name="__main__"
    )

    mocks["streamlit"].image.assert_called_once()

    image_path = (
        mocks["streamlit"]
        .image.call_args.args[0]
    )

    assert image_path.endswith("assets\\logo2.png") or (
        image_path.endswith("assets/logo2.png")
    )