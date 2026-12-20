# Changelog

All notable changes to the MinuteBots tutorials are recorded here.

**How to update:** every merged change gets its own version. Bump the patch number (`0.1.0` → `0.1.1`) unless a mentor says otherwise, add a section at the top of this list, and put the version in the PR title (for example `v0.1.1: Fix typo in deploy tutorial`).

## 0.1.16 (2026-12-20)

### Changed

- Programming the Robot now teaches **RobotPy 2027** (pre-release `2027.0.0a8`) for the **SystemCore**, replacing RobotPy 2026 and the roboRIO.
- **Python 3.15** replaces 3.14 in all tutorials, because this RobotPy version puts Python 3.15 on the robot.
- Code uses the 2027 names: `snake_case` methods (`teleop_periodic`), motor controllers from `wpilib_drivers`, `set_throttle()` / `get_throttle()` (`set_throttle(0)` to stop a motor), and Utility mode instead of Test mode.
- Testing: the built-in tests are now `tests/robot_test.py` from `wpilib.testing`.
- Deploying and Driver Station steps use the new FIRST Driver Station.
- The keyboard controller page uses the 2027 axis and button numbers.
- The sample project in `UserCode/donn/robot` is on RobotPy 2027.
- Fixed a broken link from The Robot Lifecycle to the `RobotCode` example.
- Every folder now opens on a `README.md`. Each folder's main page was renamed to `README.md` (for example `laptopSetup.md` is now `01_LaptopSetup/README.md`), and links were updated.
- Reset `Project Issues to Resolve.md` to list only the items that are not in the issues log yet.
- Added `README.md` pages for `RobotCode`, `UserCode`, `images` and the code folders inside them.
- Added a [2026 → 2027 Name Cheat Sheet](03_ProgrammingTheRobot/cheatSheet2026to2027.md), linked from Programming the Robot.

### Still to check

- The simulator window steps, deploying and the Driver Station steps have not been tried (#60, #61).
- Some screenshots still show old file and folder names. See `Project Issues to Resolve.md`.

## 0.1.14 (2026-12-17)

### Changed

- `main` is now protected. All changes go through a pull request, and at least one mentor or captain must approve it (`.github/CODEOWNERS`).

## 0.1.13 (2026-12-17)

### Changed

- Renamed the `UserSubmissions` folder to `UserCode`. All tutorials, practice file headers and paths use the new name.

## 0.1.12 (2026-12-16)

### Changed

- `Clone and Branch` now uses **mb-tutorials** from start to finish, so it matches the challenge and the next tutorial. Before, Step 1 said to clone a robot repo while the challenge used mb-tutorials.
- Students now work only in `UserSubmissions/yourName/`. A new step shows how to make that folder and a first file, and the challenge uses the single `yourName-practice` branch instead of a second `yourName-robot` branch.
- Removed the confusing "or Publish Branch" in the commit step (the branch is already published in Step 2). Added a check on GitHub that the push worked, a GitHub sign-in note, and a "pull, work, save" loop.
- The tutorial branches from `main` and now ends with a full pull request step (Step 6): update from `main`, open the PR, get a review, merge, and clean up. The challenge includes the pull request.
- Users no longer merge their own pull requests. A mentor or captain merges the approved pull request into `main` and tells them, then they clean up their laptop. Same wording in the Git Helper.
- `Your First Robot Project` starts with a new Step 1: make a fresh `yourName-robot` branch from updated `main`. Its challenge ends with a pull request. Later steps were renumbered.
- The README is now a landing page that explains everything the repository covers: what you will learn, the tutorials in order, the other folders, and how branches and pull requests work.
- The clone, branch and "read a tutorial in VS Code" steps moved from the README into `Clone and Branch`, with their pictures. Repeated notes (use `C:\repos`, publish and sync before you stop, install Git and VS Code first) now appear once. Links that pointed at the old README sections now point to `Clone and Branch`.
- Renamed the `UserChallenges` folder to `UserSubmissions` and moved it from `03_ProgrammingTheRobot` to the top of the repository. All tutorials and paths use the new name.
- `Clone and Branch` moved into `02_HowToBeginProgramming` as `00_CloneAndBranch`, before Hello World, as the "how we get started" tutorial. It was Tutorial 2 of Programming the Robot. The Programming the Robot folders and titles were renumbered (First Robot Project is now Tutorial 2 through Deploying to the Robot as Tutorial 7).
- Student work is split inside `UserSubmissions/yourName/`: `pythonBasics/` for How to Begin Programming and `robot/` for the robot project. Hello World and the practice tutorials now say to copy the practice file into `pythonBasics` and edit the copy, and the `practice.py` headers say the same. The sample project moved to `UserSubmissions/donn/robot`. Robot tutorials use `UserSubmissions/yourName/robot/`.
- Fixes from a start-to-finish walkthrough of Laptop Setup, How to Begin Programming and Programming the Robot 1 to 6 (run in a scratch clone; the GUI, Windows-only and deploy steps could not be run):
  - Tutorials 2 to 6 share one `yourName-robot` branch, with one pull request at the end of Tutorial 6. Before, Tutorial 2 told students to open a pull request and delete the branch, and Tutorials 3 to 6 never said which branch to use.
  - Testing Step 4 used a timer robot that students had already replaced in Tutorials 3 and 4, so the test failed with `AttributeError`. It now tests the controller robot with a pretend stick.
  - Robot Laptop Setup's **Next** link pointed at Clone and Branch. It now points to Your First Robot Project.
  - Students don't have to wait for a mentor to merge. They can start the next branch from `main` and delete the old branch after the merge.
  - The basics README now lists the exact commands to run a practice file. The `Output:` examples in If Statements are plain text blocks.
- New advanced tutorial `Clone and Branch 2: Update Your Branch with Rebase` (`00_CloneAndBranch/rebaseYourBranch.md`). Two students branch from the same `main`, one is merged first, and the other fetches, rebases, pushes with `--force-with-lease`, and keeps committing with a straight history. It is linked from Clone and Branch, the basics README, the landing page and the Git Helper. I ran every command in a scratch repo.
- `Clone and Branch` now needs only Laptop Setup (not Robot Laptop Setup), because it comes before the Python basics.
- The tutorial links to the Git Helper for branches, pull, conflicts, undo and pull requests.

## 0.1.11 (2026-12-16)

### Added

- `Helpers/gitHelper.md`, a Git quick reference: fetch, pull, rebase, create a branch, merge and create a pull request. It also has short extras on conflicts, stash, undoing and looking around, plus practice problems. It is linked from the README for now and is meant to be linked from other tutorials.

## 0.1.10 (2026-12-15)

### Removed

- The standard Python commands (`py -3.14`, `python3`, `pip install`) from every tutorial. Only the uv commands are left.
- The "uv or standard" choice in Laptop Setup, Robot Laptop Setup and Your First Robot Project. Each now has a single path, so Steps 2A/3A/4A are now Steps 2/3/4.

## 0.1.9 (2026-12-14)

### Fixed

- The remaining Markdown lint warnings, found by opening every page in the editor: list spacing and indentation, heading levels and captions.

## 0.1.8 (2026-12-14)

### Fixed

- Markdown lint warnings in all the tutorials: spacing, code block languages, headings, numbered lists and link text. The updating laptops page is now plain Markdown instead of HTML.
- `.markdownlint.json`, so everyone's editor checks the same rules.

## 0.1.7 (2026-12-13)

### Added

- Subsystem tutorial tasks (items 12 to 22) in `Project Issues to Resolve.md`. They cover practice subsystems based on last year's robot, and a first change to the team's robot code.

## 0.1.6 (2026-12-13)

### Added

- `Project Issues to Resolve.md`, the list of outstanding work on the tutorials.

## 0.1.5 (2026-12-13)

### Changed

- **uv comes first, standard second** in Hello World and Tutorial 3. The Debugger tutorial now says which Python to pick for each setup.
- **Removed repeated material.** Clone and Branch and Using GitHub now link to the main README's steps. Robot Laptop Setup links to Tutorial 3 for the project files. The notes about the old 2025 example are no longer repeated in Tutorials 6 and 7, and Tutorial 7 has a new challenge.

### Removed

- `02_HowToBeginProgramming/Example/`, an older copy of Make A Variable.

## 0.1.4 (2026-12-13)

### Fixed

- Spelling of the tutorial folder `5. Defineing A Function`, now `5. Defining A Function`.

## 0.1.3 (2026-12-13)

### Changed

- **The tutorials are now in numbered folders, in the order you do them:**

  | Before | Now |
| -------- | ----- |
  | (part of Programming the Robot) | `01_LaptopSetup/` |
  | `How to begin programming/` | `02_HowToBeginProgramming/` |
  | `ProgrammingTheRobot/` | `03_ProgrammingTheRobot/` |
  | `How to begin programming/Updating laptops/` | `01_LaptopSetup/UpdatingLaptops/` |
  | `How to begin programming/photonVision/` | `03_ProgrammingTheRobot/PhotonVision/` |
  | `debugger tutorial.md`, `debug_tutorial_practice.py` | `02_HowToBeginProgramming/7. Debugger/` |

- **Laptop setup is split in two.** `01_LaptopSetup` covers Git, VS Code, Python and uv. `03_ProgrammingTheRobot/01_RobotLaptopSetup` covers only the robot tools: the Visual C++ Redistributable, RobotPy and the Driver Station.
- The main README explains why this project exists, how to use it, and which folder to do next.
- All pictures are in `images/` and are named for what they show.
- Hello World shows the commands for uv and macOS/Linux, and how to get to the right folder.
- Git now ignores the simulator settings files (`simgui*.json`, `networktables.json`) in every folder, so they don't get committed by accident.

### Added

- A README for How to Begin Programming that lists its tutorials in order.

### Fixed

- The sample project link in the Programming the Robot README and the Driver Station step link in Tutorial 8.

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
