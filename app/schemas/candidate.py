from pydantic import BaseModel, ConfigDict, EmailStr, Field

class CandidateCreate(BaseModel):
  candidate_id: str = Field(min_length=1)
  full_name: str = Field(min_length=1)
  email: EmailStr
  skills: list[str]
  experience_years: float = Field(ge=0)
  
class CandidateResponse(BaseModel):
  model_config = ConfigDict(from_attributes=True)
  
  candidate_id: str
  full_name: str
  email: EmailStr
  skills: list[str]
  experience_years: float
  
  
class CandidateUpdate(BaseModel):
  full_name: str = Field(min_length=1)
  email: EmailStr
  skills: list[str]
  experience_years: float = Field(ge=0)
  
  