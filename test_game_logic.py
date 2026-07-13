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


# Tests for the bug fix: string/numeric comparison issues
def test_string_secret_numeric_guess():
    """Bug fix: When secret is stringified (like on even attempts), 
    numeric comparison should still work correctly."""
    # Secret as string "50", guess as int 60 should be "Too High"
    result = check_guess(60, "50")
    assert result == "Too High", "Should correctly handle int guess vs string secret"

def test_string_secret_string_guess():
    """When both are strings, should convert to int for proper numeric comparison."""
    result = check_guess("60", "50")
    assert result == "Too High"

def test_lexicographic_bug_scenario():
    """Verify the original bug doesn't occur: 
    String comparison of "10" > "2" is True (lexicographic),
    but numeric should be False."""
    # If secret is 2 and guess is 10
    result = check_guess(10, 2)
    assert result == "Too High", "Numeric: 10 > 2"
    
    # The old bug would have returned "Too Low" due to string comparison
    # where "10" < "2" lexicographically
    result_string = check_guess("10", "2")
    assert result_string == "Too High", "Should convert strings to ints for correct comparison"

def test_boundary_numbers():
    """Test edge cases with boundary numbers."""
    # Test with 1 and 100
    assert check_guess(100, 1) == "Too High"
    assert check_guess(1, 100) == "Too Low"
    assert check_guess(1, 1) == "Win"
    
def test_single_digit_vs_double_digit():
    """Specifically test the scenario where string comparison fails."""
    # Secret is 5, guess is 15
    result = check_guess(15, 5)
    assert result == "Too High", "15 > 5 numerically"
    
    # Secret is 50, guess is 5
    result = check_guess(5, 50)
    assert result == "Too Low", "5 < 50 numerically"


def test_decimal_guess_is_rejected():
    """Decimals should be rejected so the game only accepts whole-number guesses."""
    ok, guess_int, err = parse_guess("3.5")
    assert ok is False
    assert guess_int is None
    assert err == "Enter a whole number."
