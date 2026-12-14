from dataclasses import dataclass

@dataclass
class Candidate:
  candidate_id: str
  full_name: str
  email: str
  skills: list[str]
  experience_years: float
  
  def __post_init__(self):
        if not self.full_name.strip():
            raise ValueError("Candidate name cannot be empty")

        if "@" not in self.email or "." not in self.email:
            raise ValueError("Invalid email address")

        if self.experience_years < 0:
            raise ValueError("Experience cannot be negative")