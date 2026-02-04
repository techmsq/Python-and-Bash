# Copilot / AI Agent Instructions

Purpose: Help AI coding agents be immediately productive in this small single-file Python project.

**Repo Overview**
- **Type:** Minimal Python script. Primary file: [1_Grade_Checker.py](1_Grade_Checker.py)
- **What it does:** Reads a numeric score from stdin (`input()`), prints a letter grade.

**How to run (developer)**
- **Run interactively:** `python "1_Grade_Checker.py"` (Windows `py` launcher also works).
- **Example session:** enter `85` when prompted → output `Grade: B`.

**Key patterns & conventions**
- Single-file utility scripts live at project root and may use numeric prefixes in filenames (e.g., `1_Grade_Checker.py`).
- Scripts use direct `input()`/`print()` I/O — changes should preserve this behavior unless adding a test wrapper.

**What to change and why (practical guidance for agents)**
- Small, focused edits are preferred (the repository is tiny). For new features, add new files rather than massively refactoring the existing script.
- If adding tests, factor core logic into a small pure function (e.g., `grade_from_score(score)`) in a new module and keep `1_Grade_Checker.py` as the thin CLI shim.

**Examples (explicit snippets agents can apply)**
- To make logic testable, create `grader.py` with:

  def grade_from_score(score: int) -> str:
      if score >= 90:
          return "A"
      if score >= 80:
          return "B"
      if score >= 70:
          return "C"
      if score >= 60:
          return "D"
      return "F"

- Then update `1_Grade_Checker.py` to import and call that helper, keeping the interactive prompt unchanged for users.

**Build / test / debug notes**
- No build system or dependencies. Use the system Python 3.x interpreter.
- For quick checks, run `python -m py_compile 1_Grade_Checker.py` to validate syntax.
- Debug by running `python -m pdb 1_Grade_Checker.py` or via the editor's debugger attached to the file.

**Merging guidance (if a copilot-instructions file already exists)**
- Preserve any high-level project-specific notes already present. Add or update the sections above with examples that reference `1_Grade_Checker.py`.

If anything is unclear or you'd like me to include a small test harness + CI YAML, tell me which test runner you prefer and I'll add it.
