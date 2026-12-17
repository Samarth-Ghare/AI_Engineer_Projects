from app.models.candidate import Candidate
from app.repositories.candidate_repository import CandidateRepository
from app.services.candidate_service import CandidateService

repository = CandidateRepository()

service = CandidateService(repository)

candidate = Candidate(
    candidate_id="CAND001",
    full_name="Rahul Sharma",
    email="rahul@gmail.com",
    skills=["Python", "SQL", "FastAPI"],
    experience_years=2.5
)

service.register_candidate(candidate)
print("Candidate Registered!")

result = service.get_candidate("CAND001")
print("Candidate:", result)

print("All Candidates:", service.get_all_candidates())


service.delete_candidate("CAND001")
print("Candidate Deleted!")

print("Remaining:", service.get_all_candidates())