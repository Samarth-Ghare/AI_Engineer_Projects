
class CandidateAlreadyExistsError(Exception):
    """Raised when a candidate ID already exists."""
    pass


class CandidateNotFoundError(Exception):
    """Raised when a candidate cannot be found."""
    pass
