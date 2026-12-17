from app.models.candidate import Candidate
from app.utils.exceptions import(
  CandidateAlreadyExistsError,
  CandidateNotFoundError,
)


class CandidateRepository:
  def __init__(self):
    self.candidates: dict[str, Candidate] = {}
    
  #1 Add candidate
  def add(self, candidate: Candidate) -> None:
    if candidate.candidate_id in self.candidates:
      raise CandidateAlreadyExistsError(
        f"Candidate {candidate.candidate_id} already exists"
      )

    self.candidates[candidate.candidate_id] = candidate
  
  #2 Get Candidate By ID
  def get_by_id(self, candidate_id: str) -> Candidate | None:
    return self.candidates.get(candidate_id)
  
  #3 Get All Candidates
  def get_all(self) -> list[Candidate]:
    return list(self.candidates.values())
  
  #4 Update Candidate
  def update(self, candidate: Candidate) -> bool:
    if candidate.candidate_id not in self.candidates:
      raise CandidateNotFoundError(
        f"Candidate {candidate.candidate_id} not found"
      )
    
    self.candidates[candidate.candidate_id] = candidate
    return True
  
  # 5. Delete Candidate
  def delete(self, candidate_id:str) -> bool:
    if candidate_id not in self.candidates:
      raise CandidateNotFoundError(
        f"Candidate {candidate_id} not found"
      )
    
    del self.candidates[candidate_id]
    return True 
            