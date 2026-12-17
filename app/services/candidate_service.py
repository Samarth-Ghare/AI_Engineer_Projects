from app.models.candidate import Candidate
from app.repositories.candidate_repository import CandidateRepository
from app.utils.exceptions import CandidateNotFoundError
from app.utils.logger import get_logger

class CandidateService:
  def __init__(self, repository: CandidateRepository):
    self.repository = repository
    self.logger = get_logger(self.__class__.__name__)
  # Register Candidate
  def register_candidate(self, candidate: Candidate) -> None:
    self.repository.add(candidate)
    self.logger.info(
      "Candidate registered: %s",
      candidate.candidate_id
    )
  # get Candidate
  def get_candidate(self, candidate_id:str) -> Candidate:
    candidate = self.repository.get_by_id(candidate_id)
    
    if candidate is None:
      self.logger.warning(
        "Candidate not found: %s",
        candidate_id
      )
      raise CandidateNotFoundError(
        f"Candidate {candidate_id} not found"
      )
    self.logger.info("Candidate retrieved: %s", candidate_id)
    return candidate
  
  # Get All Candidates
  def get_all_candidates(self) -> list[Candidate]:
    return self.repository.get_all()
  
  #update Candidate
  
  def update_candidate(self, candidate: Candidate) -> Candidate:
    self.repository.update(candidate)

    self.logger.info(
      "Candidate updated: %s",
      candidate.candidate_id
    )

    return candidate
  
  # Delete Candidate
  def delete_candidate(self, candidate_id: str) -> None:
    self.repository.delete(candidate_id) 
    self.logger.info("Candidate deleted: %s", candidate_id)
   