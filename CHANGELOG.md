# Changelog

All notable changes to the MinuteBots tutorials are recorded here.

**How to update:** every merged change gets its own version. Bump the patch number (`0.1.0` → `0.1.1`) unless a mentor says otherwise, add a section at the top of this list, and put the version in the PR title (for example `v0.1.1: Fix typo in deploy tutorial`).

## 0.1.2 (2026-12-13)

### Added
- **Simulator help: using your keyboard as an Xbox controller** (`05_Simulator/keyboardController.md`). Shows how to map all 6 axes, 10 buttons and the D-pad to keys, check the mapping, and reuse it in another project. Tutorial 5 links to it.

## 0.1.1 (2026-12-10)

### Changed
- **Programming the Robot now offers two setups: uv or standard.** Students pick one in Tutorial 1 and use it throughout.
  - Tutorial 1 (Laptop Setup) has shared steps (Visual C++ Redistributable, Git, VS Code), then **Step 4A** (uv) or **Step 4B** (standard: Python 3.14 from python.org or Linux packages, RobotPy with `pip`).
  - Tutorial 3 (First Robot Project) has **Path A** (uv) and **Path B** (standard: `py -3.14 -m robotpy init` and `sync`). Both paths meet again at "Write your robot".
  - Tutorials 4–8 show each command both ways (`uv run robotpy ...` and `py -3.14 -m robotpy ...`). Tutorial 7 explains which interpreter to select for each setup, and Tutorial 8 has a separate `sync` step for each.
  - The README cheat sheet has a column for each setup.
- The standard Linux setup creates its virtual environment with `python3.14 -m venv`, so it gets Python 3.14 even when `python3` is a different version.

## 0.1.0 (2026-12-10)

### Changed
- **Programming the Robot now uses [uv](https://docs.astral.sh/uv/)** instead of `py -3.14` / `python3` / `pip`.
  - Tutorial 1 (Laptop Setup) installs uv, installs Python 3.14 with `uv python install 3.14`, and checks RobotPy with `uvx`.
  - Tutorial 3 (First Robot Project) creates a uv project (`uv init --bare`, `uv python pin 3.14`, `uv add "robotpy==2026.2.2"`, `uv run robotpy init`). It explains `pyproject.toml` (`[project]` for the laptop, `[tool.robotpy]` for the roboRIO), `uv.lock`, `.python-version` and `.venv`, and shows how to select the `.venv` interpreter in VS Code.
  - Tutorials 4–8 use `uv run robotpy ...` for every command. Deploy runs `uv sync`, then `uv run robotpy sync --no-install`.
  - The Programming the Robot README has a uv cheat sheet and a "What every robot project folder contains" section.
- The `donn_robot` sample project is a uv project (`[project]` table, `uv.lock`, `.python-version`).
- The root `.gitignore` ignores `.venv/`.
