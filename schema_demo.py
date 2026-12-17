
from app.schemas.candidate import CandidateCreate

candidate = CandidateCreate(
    candidate_id="CAND001",
    full_name="Rahul Sharma",
    email="rahul@gmail.com",
    skills=["Python", "SQL"],
    experience_years=2.5
)

print(candidate.model_dump())

print("\nTesting invalid email...")

try:
    CandidateCreate(
        candidate_id="CAND002",
        full_name="Amit",
        email="invalid-email",
        skills=["Python"],
        experience_years=2
    )
except Exception as error:
    print("Validation error caught successfully!")
    print(error)
