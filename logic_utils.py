def get_range_for_difficulty(difficulty: str):
    """Return (low, high) inclusive range for a given difficulty."""
    raise NotImplementedError("Refactor this function from app.py into logic_utils.py")


def parse_guess(raw: str, low: int, high: int):
    """
    Parse user input into an int guess and validate it is within [low, high].

    Returns: (ok: bool, guess_int: int | None, error_message: str | None)
    """
    # FIX: parse_guess was a stub raising NotImplementedError. (The AI) moved the
    # full implementation from app.py into logic_utils.py so it can be imported
    # and tested independently. The signature was updated to include low and high
    # so the range check (including rejection of negative numbers) lives here
    # rather than in the UI layer.
    if raw is None:
        return False, None, "Enter a guess."

    if raw == "":
        return False, None, "Enter a guess."

    try:
        if "." in raw:
            value = int(float(raw))
        else:
            value = int(raw)
    except Exception:
        return False, None, "That is not a number."

    if value < low or value > high:
        return False, None, f"Guess must be between {low} and {high}."

    return True, value, None


def check_guess(guess, secret):
    """
    Compare guess to secret and return the outcome string.

    Returns: "Win", "Too High", or "Too Low"
    """
    # FIX: I noticed all tests were failing. (The AI) diagnosed that
    # check_guess was returning a tuple (outcome, message) but the tests expected
    # only the outcome string. We changed the return to a single string here.
    if guess == secret:
        return "Win"

    try:
        if guess > secret:
            return "Too High"
        else:
            return "Too Low"
    except TypeError:
        g = str(guess)
        if g == secret:
            return "Win"
        if g > secret:
            return "Too High"
        return "Too Low"


def update_score(current_score: int, outcome: str, attempt_number: int):
    """Update score based on outcome and attempt number."""
    raise NotImplementedError("Refactor this function from app.py into logic_utils.py")
