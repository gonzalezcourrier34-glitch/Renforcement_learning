from fastapi import APIRouter

from services.schemas_pydantic import SimulationResult
from services.simulation_services import simulation_service

router = APIRouter(
    prefix="/simulation",
    tags=["Simulation"]
)

@router.post("/start", response_model=SimulationResult)
def start_simulation():
    return simulation_service.run_episode()

@router.get("/status")
def simulation_status():
    return simulation_service.get_status()

@router.get("/step")
def next_step():
    return simulation_service.next_step()