from fastapi import APIRouter
from services.monitoring_services import monitoring_service

router = APIRouter(prefix="/monitoring", tags=["Monitoring"])

@router.get("/episodes")
def get_episodes():
    return monitoring_service.get_episodes()

@router.get("/steps")
def get_steps():
    return monitoring_service.get_steps()

@router.get("/last-simulation")
def get_last_simulation():
    return monitoring_service.get_last_simulation()

@router.get("/summary")
def summary():
    return monitoring_service.get_summary()

@router.get("/actions")
def actions():
    return monitoring_service.get_action_distribution()

@router.get("/angle-action")
def angle_action():
    return monitoring_service.get_angle_vs_action()

@router.get("/velocity-engine")
def velocity_engine():
    return monitoring_service.get_velocity_vs_engine()

@router.get("/reward-curve")
def reward_curve():
    return monitoring_service.get_reward_curve()

@router.get("/variables")
def variables():
    return monitoring_service.get_variables_table()