from app.models.candidate import Candidate
from app.repositories.candidate_repository import CandidateRepository

repository = CandidateRepository()
candidate = Candidate(
  candidate_id = "ST-1234",
  full_name = "Samarth Suresh Ghare",
  email = "ghaesamarth2@gmail.com",
  skills = ['Python', 'Java', 'Full Stack', 6],
  experience_years = 5)
  
repository.add(candidate)
# print(candidate.full_name)
# print(candidate.email)
# print(candidate.skills)
print(repository.candidates)