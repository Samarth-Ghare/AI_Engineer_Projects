
import pytest

from app.models.candidate import Candidate


def test_create_valid_candidate():
    candidate = Candidate(
        candidate_id="CAND001",
        full_name="Rahul Sharma",
        email="rahul@gmail.com",
        skills=["Python", "SQL"],
        experience_years=2.5
    )

    assert candidate.full_name == "Rahul Sharma"
    assert candidate.email == "rahul@gmail.com"
    assert candidate.experience_years == 2.5


def test_candidate_name_cannot_be_empty():
    with pytest.raises(ValueError):
        Candidate(
            candidate_id="CAND002",
            full_name="   ",
            email="rahul@gmail.com",
            skills=["Python"],
            experience_years=2.5
        )


def test_candidate_email_must_be_valid():
    with pytest.raises(ValueError):
        Candidate(
            candidate_id="CAND003",
            full_name="Rahul Sharma",
            email="invalid-email",
            skills=["Python"],
            experience_years=2.5
        )


def test_experience_cannot_be_negative():
    with pytest.raises(ValueError):
        Candidate(
            candidate_id="CAND004",
            full_name="Rahul Sharma",
            email="rahul@gmail.com",
            skills=["Python"],
            experience_years=-2
        )
