# Requirements: Function-Based Calculator

## Objective
Build a calculator using functions, a dictionary-based dispatcher, and a
maintained calculation history — without using `try/except`.

---

## Core Requirements

### 1. Operation Functions
Implement each arithmetic operation as its own function:
- `add(a, b)` → returns `a + b`
- `subtract(a, b)` → returns `a - b`
- `multiply(a, b)` → returns `a * b`
- `divide(a, b)` → returns `a / b`
  - If `b == 0`, return the string `"Error: Cannot divide by zero"` instead of dividing
- `power(a, b)` → returns `a ** b`

### 2. Operations Dictionary
Store all operations in a single dictionary mapping operator symbols to their
corresponding functions:

```python
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "^": power,
}
```

- Adding a new operation should require **only one new dictionary entry**,
  with no changes to `calculate()`.

### 3. `calculate()` Function
A single function, `calculate(op, a, b)`, that:
- Checks if `op` exists in the `operations` dictionary
  - If not, returns the string `"Error: '{op}' is not a supported operation"`
- If valid, calls the matching function with `a` and `b` directly
  (inputs assumed to already be numbers — no manual validation/conversion)
- No `try/except` anywhere in the program — all errors must be returned as
  plain strings, not raised as exceptions
- Logs every calculation (including errors) into the history list
- Returns the result (or the error string)

### 4. History Tracking
Maintain a `history` list where each entry is a dictionary:

```python
{"op": ..., "a": ..., "b": ..., "result": ...}
```

Every call to `calculate()` — successful or not — must be appended to history.

### 5. History Utilities
- `show_history()` → prints all past calculations in a readable format
- `clear_history()` → empties the history list
- `show_errors_only()` → uses `filter()` to display only the calculations
  whose result was an error string

---

## Constraints
- Division-by-zero should be a guard edge-case (handle with a plain
  `if` check)

## Assignment Goals (interesting and assignments for you guys)
- Add a new operation (e.g. average) using a `lambda` directly in the
  operations dictionary
- Add a "memory" feature that recalls the last result in a new calculation
- Add a `%` (modulus) operation feature into the calculator
- Add a choice-based operation for the calculator (1. ADD, 2. SUBTRACT ... 7. SHOW HISTORY, 8. CLEAR HISTORY)