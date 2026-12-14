from app.models.candidate import Candidate
from app.repositories.candidate_repository import CandidateRepository

repository = CandidateRepository()

candidate = Candidate(
    candidate_id="CAND001",
    full_name="Rahul Sharma",
    email="rahul@gmail.com",
    skills=["Python", "SQL", "Machine Learning"],
    experience_years=2.5
)

# Add candidate
repository.add(candidate)
print("Candidate added!")

# Retrieve candidate
result = repository.get_by_id("CAND001")
print("Retrieved:", result)

# Get all candidates
print("All candidates:", repository.get_all())

# Update candidate
updated_candidate = Candidate(
    candidate_id="CAND001",
    full_name="Rahul Sharma",
    email="rahul@gmail.com",
    skills=["Python", "SQL", "FastAPI"],
    experience_years=3.0
)

print("Updated:", repository.update(updated_candidate))

# Delete candidate
print("Deleted:", repository.delete("CAND001"))

# Check remaining records
print("Remaining:", repository.get_all())
