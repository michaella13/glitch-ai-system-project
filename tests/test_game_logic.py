from logic_utils import check_guess, parse_guess

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    result = check_guess(50, 50)
    assert result == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    result = check_guess(60, 50)
    assert result == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    result = check_guess(40, 50)
    assert result == "Too Low"

def test_negative_guess_is_rejected():
    # FIX: parse_guess previously only checked number format but not bounds,
    # so negative numbers like -5 were accepted as valid guesses. (The AI) added
    # a range check using low and high parameters. This test confirms that a
    # negative guess is rejected with ok=False and an appropriate error message.
    ok, value, err = parse_guess("-5", 1, 100)
    assert ok is False
    assert value is None
    assert err == "Guess must be between 1 and 100."


def test_hint_direction_not_inverted_by_string_comparison():
    # Regression test for the bug where secret was cast to str on even attempts,
    # causing lexicographic comparison instead of numeric.
    # Example: guess=9, secret=50 → numerically 9 < 50 → "Too Low"
    # But with string comparison: "9" > "50" (lexicographic) → wrong "Too High"
    # The fix ensures secret is always passed as int, so this must return "Too Low".
    result = check_guess(9, 50)
    assert result == "Too Low", (
        "Hint direction is inverted — secret may have been compared as a string"
    )
