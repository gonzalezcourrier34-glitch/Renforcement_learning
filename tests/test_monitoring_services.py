import pytest

from services.monitoring_services import MonitoringService


@pytest.fixture
def service():
    return MonitoringService()


@pytest.fixture
def sample_simulation():
    return {
        "total_reward": 120.5,
        "n_steps": 3,
        "success": True,
        "history": [
            {
                "step": 1,
                "action": 2,
                "reward": 1.0,
                "total_reward": 1.0,
                "done": False,
                "observation": [
                    0.1, 0.2,
                    0.3, 0.4,
                    0.5, 0.6,
                    0.0, 1.0
                ]
            },
            {
                "step": 2,
                "action": 1,
                "reward": 2.0,
                "total_reward": 3.0,
                "done": False,
                "observation": [
                    0.2, 0.3,
                    0.4, 0.5,
                    0.6, 0.7,
                    1.0, 0.0
                ]
            },
            {
                "step": 3,
                "action": 0,
                "reward": 3.0,
                "total_reward": 6.0,
                "done": True,
                "observation": [
                    0.3, 0.4,
                    0.5, 0.6,
                    0.7, 0.8,
                    1.0, 1.0
                ]
            },
        ]
    }


def test_save_simulation(service, sample_simulation):
    service.save_simulation(sample_simulation)

    assert service.last_simulation == sample_simulation
    assert len(service.episodes) == 1
    assert service.episodes[0]["total_reward"] == 120.5
    assert service.episodes[0]["success"] is True


def test_get_summary_empty(service):
    summary = service.get_summary()

    assert summary["n_episodes"] == 0
    assert summary["mean_reward"] == 0.0
    assert summary["best_reward"] == 0.0


def test_get_summary(service, sample_simulation):
    service.save_simulation(sample_simulation)

    summary = service.get_summary()

    assert summary["n_episodes"] == 1
    assert summary["best_reward"] == 120.5
    assert summary["success_rate"] == 1.0


def test_get_last_simulation_default(service):
    simulation = service.get_last_simulation()

    assert simulation["history"] == []
    assert simulation["success"] is False


def test_get_last_simulation(service, sample_simulation):
    service.save_simulation(sample_simulation)

    assert service.get_last_simulation() == sample_simulation


def test_get_episodes(service, sample_simulation):
    service.save_simulation(sample_simulation)

    episodes = service.get_episodes()

    assert len(episodes) == 1
    assert episodes[0]["episode_id"] == 1


def test_get_steps(service, sample_simulation):
    service.save_simulation(sample_simulation)

    steps = service.get_steps()

    assert len(steps) == 3
    assert steps[0]["Step"] == 1
    assert steps[0]["Action_Label"] == "Main"


def test_action_distribution(service, sample_simulation):
    service.save_simulation(sample_simulation)

    actions = service.get_action_distribution()

    assert len(actions) == 4
    assert sum(item["Count"] for item in actions) == 3


def test_angle_vs_action(service, sample_simulation):
    service.save_simulation(sample_simulation)

    data = service.get_angle_vs_action()

    assert len(data) == 3
    assert "Angle" in data[0]


def test_velocity_vs_engine(service, sample_simulation):
    service.save_simulation(sample_simulation)

    data = service.get_velocity_vs_engine()

    assert len(data) == 3
    assert "Velocity_Y" in data[0]


def test_reward_curve(service, sample_simulation):
    service.save_simulation(sample_simulation)

    rewards = service.get_reward_curve()

    assert len(rewards) == 3
    assert rewards[0]["Reward"] == 1.0


def test_variables_table(service, sample_simulation):
    service.save_simulation(sample_simulation)

    table = service.get_variables_table()

    assert len(table) == 3
    assert "Position_X" in table[0]
    assert "Right_Leg_Contact" in table[0]


def test_engine_usage_summary(service, sample_simulation):
    service.save_simulation(sample_simulation)

    summary = service.get_engine_usage_summary()

    assert summary["nothing"] == 1
    assert summary["left"] == 1
    assert summary["main"] == 1
    assert summary["right"] == 0