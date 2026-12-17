
from app.models.candidate import Candidate
from app.repositories.candidate_repository import CandidateRepository
from app.services.candidate_service import CandidateService
from app.utils.exceptions import (
    CandidateAlreadyExistsError,
    CandidateNotFoundError,
)

repository = CandidateRepository()
service = CandidateService(repository)

candidate = Candidate(
    candidate_id="CAND001",
    full_name="Rahul Sharma",
    email="rahul@gmail.com",
    skills=["Python", "SQL"],
    experience_years=2.5
)

# Register candidate
try:
    service.register_candidate(candidate)
    print("Candidate registered successfully")

except CandidateAlreadyExistsError as error:
    print("Registration error:", error)

# Try registering duplicate candidate
try:
    service.register_candidate(candidate)

except CandidateAlreadyExistsError as error:
    print("Duplicate error:", error)

# Search for missing candidate
try:
    service.get_candidate("CAND999")

except CandidateNotFoundError as error:
    print("Search error:", error)

# Try deleting missing candidate
try:
    service.delete_candidate("CAND999")

except CandidateNotFoundError as error:
    print("Delete error:", error)
