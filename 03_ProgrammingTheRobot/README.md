# Programming the Robot

These tutorials take you from adding the robot tools to your laptop through writing, testing and simulating Python robot code, then deploy it to the robot's **roboRIO**.

Our robot code is written in **Python** using **RobotPy**, the Python version of **WPILib** (the official FIRST Robotics Competition programming library). We write and run all of our code in **VS Code**. You can install Python and RobotPy either with **[uv](https://docs.astral.sh/uv/)** or the standard way with `pip`; [Laptop Setup](../01_LaptopSetup/laptopSetup.md) explains both, and every tutorial shows the commands for each. These tutorials use **RobotPy 2026** (currently `2026.2.2`) on **Python 3.14**; confirm the exact version with a mentor or the current team project.

## Before you start
You should have finished [Laptop Setup](../01_LaptopSetup/laptopSetup.md) (Git, VS Code and Python) and the [How to Begin Programming](../02_HowToBeginProgramming/README.md) tutorials first (at least Hello World through Defining A Function). You need to know what a variable, an `if` statement, a loop and a function are.

## Do these in order

| # | Tutorial | What you will be able to do at the end |
|---|----------|----------------------------------------|
| 1 | [Robot Laptop Setup](01_RobotLaptopSetup/robotLaptopSetup.md) | Add RobotPy to your laptop, with uv or the standard setup |
| 2 | [Clone and Branch](02_CloneAndBranch/cloneAndBranch.md) | Get a copy of a team robot repository and make your own branch |
| 3 | [Your First Robot Project](03_FirstRobotProject/firstRobotProject.md) | Create a 2026 robot project from scratch (uv or standard) and understand each file |
| 4 | [The Robot Lifecycle](04_RobotLifecycle/robotLifecycle.md) | Explain when the `Init`, `Periodic` and `Exit` methods run |
| 5 | [Running the Simulator](05_Simulator/simulator.md) | Run robot code on your laptop without a robot, drive it with a controller or keyboard, and view NetworkTables |
| 6 | [Testing Robot Code](06_TestingRobotCode/testingRobotCode.md) | Run automatic tests and write your own |
| 7 | [Debugging Robot Code](07_DebuggingRobotCode/debuggingRobotCode.md) | Pause robot code with breakpoints while the simulator is running |
| 8 | [Deploying to the Robot](08_DeployToRobot/deployToRobot.md) | Deploy your code to the roboRIO and drive with the FRC Driver Station |

Extra: [PhotonVision](PhotonVision/photonVision.md) covers setting up the robot's vision computer (this one isn't finished yet).

## Quick command cheat sheet
Run these in the VS Code terminal, **inside the folder that has `robot.py` in it**. Use the column for the setup you chose in [Laptop Setup](../01_LaptopSetup/laptopSetup.md).

The standard column shows the Windows form `py -3.14`. On macOS, use `python3` instead (after checking it is Python 3.14). On Linux, activate your virtual environment and use `python`. The uv commands are the same on every operating system.

| What it does | uv setup | Standard setup | Needs internet? | Needs robot? |
|--------------|----------|----------------|-----------------|--------------|
| Installs the exact packages from `pyproject.toml` on your laptop | `uv sync` | `py -3.14 -m robotpy sync` | **Yes** | No |
| Downloads the packages the **roboRIO** needs, so you can deploy without internet | `uv run robotpy sync --no-install` | (done by the `sync` above) | **Yes** | No |
| Creates a new robot project (see Tutorial 3) | `uv run robotpy init` | `py -3.14 -m robotpy init` | No | No |
| Runs your code in the simulator | `uv run robotpy sim` | `py -3.14 -m robotpy sim` | No | No |
| Runs automatic tests on your code | `uv run robotpy test` | `py -3.14 -m robotpy test` | No | No |
| Tests your code, then copies it to the roboRIO and starts it | `uv run robotpy deploy` | `py -3.14 -m robotpy deploy` | No | **Yes** |
| Adds a package | `uv add "<package>==<version>"`, and also add it to `[tool.robotpy]` | Add it to `[tool.robotpy]`, then `sync` | **Yes** | No |

> **Don't mix the two in one project.** With uv, always go through `uv run` (not `pip install` or `py -3.14 -m robotpy`), so that every laptop uses the project's pinned versions.

## What every robot project folder contains
This is a project set up with uv. A standard-setup project has the same files except `uv.lock`, `.python-version` and `.venv/`, and its `pyproject.toml` only needs the `[tool.robotpy]` section.

Each robot project is its own uv project, in the folder that has `robot.py`. RobotPy needs `pyproject.toml` right next to `robot.py`, so there is **no** single uv project for the whole repository.

```text
donn/
├── robot.py            your robot code
├── pyproject.toml      [project] = laptop packages (uv), [tool.robotpy] = roboRIO packages (RobotPy)
├── uv.lock             exact package versions, written by uv
├── .python-version     3.14
├── .gitignore          made by `robotpy init`
├── tests/              automatic tests (Tutorial 6)
└── .venv/              installed packages: NOT committed
```

Commit `pyproject.toml`, `uv.lock` and `.python-version` along with your code. Never commit `.venv/`. The [sample project](UserChallenges/donn) has all three uv files.

> RobotPy 2026 uses `camelCase` names such as `teleopPeriodic`. The tutorials use those names from the start. The `RobotCode/robotPeriodicAndInit` project is a historical RobotPy 2025 example; do not use it as the version reference for these lessons.

> RobotPy 2027 (for the new Systemcore robot computer) is still prerelease. These tutorials will move to 2027 after the 2026 season ends; until then, stay on the 2026 version pinned by the team project.

Stuck? Ask an experienced programming team member, a captain or a mentor. Everyone got stuck on this stuff the first time.
