# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the fixed app: `python -m streamlit run app.py`

## 🕵️‍♂️ What Was Broken (And Now Fixed)

### **Bug 1: State Persistence – Secret Number Changes Every Click**
- **Problem**: The secret number would regenerate on every button press because `st.session_state.secret` wasn't initialized before the form was rendered. Streamlit would rerun the script, hitting `random.randint()` again.
- **Fix**: Initialize `st.session_state.secret` at app startup (before any user input). Now the secret persists across reruns.
- **Code Change**: In `app.py`, moved all `st.session_state` initializations to the top, before the form.

### **Bug 2: Inverted Hint Logic – "Higher" When You Should Go Lower**
- **Problem**: The comparison operators in `check_guess()` were backwards. When `guess > secret`, the function returned "Too Low" instead of "Too High."
- **Fix**: Corrected the operators: `if guess > secret: return "Too High"` instead of returning "Too Low".
- **Code Change**: Moved `check_guess()` into `logic_utils.py` with correct logic; wrote 9 unit tests to verify all comparison cases.

### **Bug 3: Decimal Input Accepted But Broken**
- **Problem**: The parser used `int(float(raw))` which would silently convert "3.5" to 3, then cause floor-division syntax on the same line (`// Fixed Code:`). The `//` operator is floor division, not a comment.
- **Fix**: Explicitly reject decimal input with a user-friendly error message: "Enter a whole number."
- **Code Change**: Updated `parse_guess()` to check for "." and return an error instead of converting.

---

## 📝 Documentation & Testing

### **Bug Reproduction Evidence**
See [reflection.md](reflection.md#1-what-was-broken-when-you-started) for a detailed bug reproduction table showing inputs, expected behavior, and actual behavior before and after fixes.

### **Three Bugs Identified & Fixed**
1. **State persistence**: Secret regenerated on each button click → Fixed with `st.session_state` initialization
2. **Inverted hint logic**: "Too High" when should be "Too Low" → Fixed by correcting comparison operators
3. **Decimal handling**: Accepted decimals but caused syntax errors → Fixed by rejecting decimals explicitly

### **AI Collaboration & Critique**
See [reflection.md](reflection.md#2-how-did-you-use-ai-as-a-teammate) for:
- One correct AI suggestion (refactoring into `logic_utils.py`) and how it was verified
- One misleading AI suggestion (the `int(float())` approach) and why it failed

---

## 📸 Demo Walkthrough

Here's how to verify the fixed game works end-to-end:

1. **Start the game**:
   ```bash
   python -m streamlit run app.py
   ```
   → Browser opens to `http://localhost:8501`

2. **Check the debug panel**:
   - Click "Developer Debug Info" to expand it
   - Note the **Secret** number (e.g., 47)
   - This number **will not change** as you play (state is now fixed)

3. **Play a test game**:
   - Guess **35** → Secret is 47 → Game says **"📈 Go HIGHER!"** ✅ (Correct)
   - Guess **60** → Secret is 47 → Game says **"📉 Go LOWER!"** ✅ (Correct)
   - Guess **47** → Game says **"🎉 Correct!"** → Balloons appear ✅ (Win state works)

4. **Verify edge cases**:
   - Try entering **"3.5"** as a guess → Error: "Enter a whole number." ✅ (Decimal rejection works)
   - Try entering **"abc"** as a guess → Error: "That is not a number." ✅ (Validation works)

---

## 🧪 Test Results

All 9 unit tests pass:

```
========= pytest output ==========
tests/test_game_logic.py::test_winning_guess PASSED
tests/test_game_logic.py::test_guess_too_high PASSED
tests/test_game_logic.py::test_guess_too_low PASSED
tests/test_game_logic.py::test_string_secret_numeric_guess PASSED
tests/test_game_logic.py::test_string_secret_string_guess PASSED
tests/test_game_logic.py::test_lexicographic_bug_scenario PASSED
tests/test_game_logic.py::test_boundary_numbers PASSED
tests/test_game_logic.py::test_single_digit_vs_double_digit PASSED
tests/test_game_logic.py::test_decimal_guess_is_rejected PASSED

========= 9 passed in 0.03s ==========
```

**What each test verifies:**
- `test_winning_guess()`: If guess equals secret, return "Win"
- `test_guess_too_high()`: If guess > secret, return "Too High" (this caught the inverted logic bug)
- `test_guess_too_low()`: If guess < secret, return "Too Low"
- `test_string_secret_numeric_guess()`: Mixed types (string vs int) are coerced correctly
- `test_string_secret_string_guess()`: Both-string inputs are compared numerically, not lexicographically
- `test_lexicographic_bug_scenario()`: String comparison of "10" < "2" is False numerically (was a potential bug path)
- `test_boundary_numbers()`: Edge cases (1, 100) compare correctly
- `test_single_digit_vs_double_digit()`: 5 vs 15 comparisons work (single-digit edge case)
- `test_decimal_guess_is_rejected()`: Decimal input "3.5" is rejected, not silently converted

---

## 📂 Project Structure

```
Game Glitch Investigator/
├── app.py                      # Main Streamlit app (uses logic_utils)
├── logic_utils.py              # Extracted game logic module (tested)
├── tests/
│   └── test_game_logic.py      # Unit tests for check_guess & parse_guess
├── README.md                   # This file
├── reflection.md               # Detailed bug analysis & learning reflection
├── ai_interactions.md          # AI collaboration log (stretch features)
├── requirements.txt            # Dependencies: streamlit, pytest
└── FIXES_SUMMARY.md            # (Implicit) See reflection.md for bug table
```

---

## 🚀 Key Fixes Summary

| Fix | Before | After | Test Coverage |
|-----|--------|-------|----------------|
| Session state persistence | Secret changed every click | Secret stays constant | ✅ Manual testing |
| Hint logic | Hints were backwards | Hints are correct | ✅ 3 unit tests (`test_guess_too_high`, `test_too_low`, `test_winning`) |
| Decimal input | Silently converted, caused syntax error | Rejected with user error | ✅ `test_decimal_guess_is_rejected` |

---

## 💡 Lessons Learned

1. **Test the specific edge case, not just the happy path**: Writing `test_decimal_guess_is_rejected()` caught a subtle syntax bug that could have shipped to users.
2. **Move logic into separate modules early, then test**: By extracting `check_guess()` into `logic_utils.py`, I could write clean unit tests without needing Streamlit's browser.
3. **Verify AI suggestions by hand before trusting them**: The `int(float())` suggestion sounded reasonable but had hidden edge-case issues. Always ask "what if the input is X?" before accepting a fix.
4. **Use `st.session_state` for any state that should survive reruns**: This is the core of Streamlit programming and was the most critical fix in this project.

---

## 🛠️ How to Extend This Project

- **Difficulty settings**: Adjust ranges in `get_range_for_difficulty()`
- **Scoring system**: Modify `update_score()` logic in `logic_utils.py`
- **UI enhancements**: The app uses emojis (🎮, 📉, 📈, 🎉) to make feedback clear and engaging
- **Leaderboard**: Store game history in `st.session_state` and display top scores
