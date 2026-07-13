# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

The game had two critical bugs that made it unplayable: the secret number would change on every button click (state wasn't persisted), and the comparison logic was backwards—the hints said "Go Higher" when the guess was actually too low, and vice versa. When I first played, I guessed 50 against a secret of 75, and the game said "Too High" when it should have said "Too Low." Additionally, the secret number visible in the debug panel changed every time I submitted a guess, confirming the state persistence issue. These bugs made winning impossible and destroyed player trust in the game's feedback.

- What did the game look like the first time you ran it? It looked like a normal guessing game with a sidebar showing difficulty, a text input box, and hint messages. But every time I clicked "Submit Guess," the debug panel showed a different secret number, and the hints consistently pointed in the wrong direction.
- List at least two concrete bugs you noticed at the start
  1. **State persistence bug**: The secret number changed every button click because `st.session_state.secret` wasn't initialized before the form input, so Streamlit would re-run and regenerate it.
  2. **Inverted hint logic**: The `check_guess()` function in `app.py` had the comparison operators backwards—when `guess > secret`, it returned "Too Low" instead of "Too High."

**Bug Reproduction Log**

Document at least 3 bugs you found. Add rows as needed.

| Input | Secret | Expected Output | Actual Output (Before Fix) | Cause | Status |
|-------|--------|-----------------|----------------------------|-------|--------|
| 50 | 75 | "Too Low" | "Too High" | Inverted `>` and `<` operators in `check_guess()` | ✅ Fixed |
| 80 | 75 | "Too High" | "Too Low" | Same inverted logic | ✅ Fixed |
| (any guess) | (debug panel showed 42) | Secret stays 42 | Secret changes to 37, 51, 44... on each submit | `st.session_state.secret` not initialized before form reruns | ✅ Fixed |
| "3.5" | 50 | Reject with error | Converted to 3 (floor division), passed to comparison | `parse_guess()` used `int(float(raw))` without rejecting decimals | ✅ Fixed |

---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project? Gemini and GitHub Copilot (via VS Code).
- Give one example of an AI suggestion that was correct.
  **AI Suggestion**: "Move the `check_guess()` logic into a separate module `logic_utils.py` so you can test it independently."
  **Verification**: I created `logic_utils.py`, moved the function, and wrote unit tests for all comparison cases (`check_guess(60, 50)` → "Too High", `check_guess(40, 50)` → "Too Low", etc.). All tests passed immediately, confirming the fix was clean and reusable.
  
- Give one example of an AI suggestion that was incorrect or misleading.
  **AI Suggestion**: "You can use `int(float(raw_input))` to handle decimal guesses gracefully."
  **Why it failed**: This suggestion converts "3.5" to 3 without error feedback. The game should only accept whole numbers. I caught this by writing a regression test (`test_decimal_guess_is_rejected()`) and then fixed it by explicitly rejecting any input containing a decimal point with a clear error message.

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed?
  I tested each fix in two ways: (1) manually in the running Streamlit app by playing a test game and checking the debug panel for correct secret persistence and accurate hints, and (2) by writing and running pytest test cases that verified the expected behavior with specific inputs.
  
- Describe at least one test you ran (manual or using pytest) and what it showed you about your code.
  **Test**: `test_guess_too_high()` — Call `check_guess(60, 50)` and assert it returns "Too High".
  **Result**: This test failed before the fix (returned "Too Low"), confirming the inverted logic. After moving the logic to `logic_utils.py` and correcting the operators, it passed. This showed me the original comparison was wrong at a fundamental level.
  
- Did AI help you design or understand any tests? How?
  Yes. Copilot helped me understand the concept: "You need to test both directions—if the guess is higher, the secret, and if it's lower. Also test the win condition and edge cases like string vs int mismatches." This led me to write tests like `test_string_secret_numeric_guess()`, which caught a subtle type-coercion bug I hadn't noticed.

---

## 4. What did you learn about Streamlit and state?

- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?
  I'd explain it like this: "Streamlit re-runs your entire script from top to bottom every time a user interacts with the app—like clicking a button or typing in a text box. If you want to keep a value (like a secret number) from disappearing on the next rerun, you have to store it in `st.session_state`, which is like a notebook that survives across reruns. Without it, your variable gets recreated fresh each time, and you lose all progress. That's why our game was generating a new secret number on every guess—we forgot to use session state!"

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
  **Writing tests as soon as I move code into a reusable module.** In this project, I extracted `check_guess()` into `logic_utils.py` and immediately wrote unit tests for it. This caught bugs early (like the inverted operators and string comparison issues) and gave me confidence that the code was solid before I integrated it back into the main app. I'll make this a standard practice.
  
- What is one thing you would do differently next time you work with AI on a coding task?
  I would ask the AI to explain **why** a suggestion works before applying it, not just what to do. When the AI suggested `int(float(raw))` for decimal handling, I should have asked "What happens if the user enters 3.5?" and thought through the edge case. Testing that specific edge case immediately (even before writing the full test suite) would have caught the issue faster.
  
- In one or two sentences, describe how this project changed the way you think about AI generated code.
  This project showed me that AI code is a starting point, not a finished product. The hints were backwards, the state was broken, and the decimal handling was incomplete—but each issue became an opportunity to learn. I now see AI as a collaborative tool: it gives me ideas and structure, but **I** have to test, debug, and verify. That partnership feels more realistic than assuming AI code is production-ready.
