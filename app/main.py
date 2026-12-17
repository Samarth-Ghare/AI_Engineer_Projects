from fastapi import FastAPI, HTTPException, status

from app.models.candidate import Candidate
from app.repositories.candidate_repository import CandidateRepository
from app.services.candidate_service import CandidateService
from app.schemas.candidate import CandidateCreate, CandidateResponse, CandidateUpdate
from app.utils.exceptions import CandidateAlreadyExistsError, CandidateNotFoundError

app = FastAPI(
  title = "Candidate Management API",
  description="REST API for managing candidate information",
  version="1.0.0"
)

repository = CandidateRepository()
service = CandidateService(repository)

@app.get("/")   #This is called a decorator.
def home():
  return {
    "message": "Welcome To Candidate Management API",
    "status": "running"
  }
  
@app.get("/health")
def health_check():
  return {
    "status": "healthy"
  }
  
@app.post(
  "/candidates",
  response_model=CandidateResponse,
  status_code=status.HTTP_201_CREATED
)
def create_candidate(candidate_data: CandidateCreate):
  candidate = Candidate(**candidate_data.model_dump())
  # model_dump() converts the Pydantic object into a dictionary.

  # ** unpacks that dictionary into the Candidate constructor.
  try:
    service.register_candidate(candidate)
  
  except CandidateAlreadyExistsError as error:
    raise HTTPException(
      status_code=status.HTTP_409_CONFLICT,
      detail = str(error)
    )
    
  return candidate


@app.get(
  "/candidates",
  response_model=list[CandidateResponse]
)

def get_all_candidates():
  return service.get_all_candidates()

@app.get(
  "/candidates/{candidate_id}",
  response_model = CandidateResponse
)

def get_candidate(candidate_id:str):
  try:
    return service.get_candidate(candidate_id)
  
  except CandidateNotFoundError:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail=f"candiate {candidate_id} not found"
    )
    
@app.put(
  "/candidates/{candidate_id}",
  response_model = CandidateResponse
)

def update_candidate(
  candidate_id: str,
  candidate_data: CandidateUpdate
):
  candidate = Candidate(
    candidate_id = candidate_id,
    **candidate_data.model_dump()
  )
  
  try:
    return service.update_candidate(candidate)
  
  except CandidateNotFoundError:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail=f"Candidate {candidate_id} not found"
    )
    
@app.delete(
  "/candidates/{candidate_id}",
  status_code=status.HTTP_204_NO_CONTENT
)

def delete_candidate(candidate_id: str):
  try:
    service.delete_candidate(candidate_id)
  except CandidateNotFoundError:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail = f" Candidate {candidate_id} not found"
    )
    
    