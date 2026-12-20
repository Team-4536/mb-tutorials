# Programming the Robot

These tutorials take you from adding the robot tools to your laptop through writing, testing and simulating Python robot code, then deploy it to the robot's **SystemCore**.

Our robot code is written in **Python** using **RobotPy**, the Python version of **WPILib** (the official FIRST Robotics Competition programming library). We write and run all of our code in **VS Code**. We install Python and RobotPy with **[uv](https://docs.astral.sh/uv/)**; [Laptop Setup](../01_LaptopSetup/README.md) explains how, and every tutorial shows the uv commands. These tutorials use **RobotPy 2027** (currently the pre-release `2027.0.0a8`) on **Python 3.15**; confirm the exact version with a mentor or the current team project.

> ⚠️ **2027 is still a pre-release.** RobotPy 2027, SystemCore and the new Driver Station can all still change. If something here doesn't match what you see, tell a mentor.

## Before you start

You should have finished [Laptop Setup](../01_LaptopSetup/README.md) (Git, VS Code and Python) and the [How to Begin Programming](../02_HowToBeginProgramming/README.md) tutorials first, which include [Clone and Branch](../02_HowToBeginProgramming/00_CloneAndBranch/README.md) (at least Hello World through Defining A Function). You need to know what a variable, an `if` statement, a loop and a function are.

## Do these in order

| # | Tutorial | What you will be able to do at the end |
| --- | ---------- | ---------------------------------------- |
| 1 | [Robot Laptop Setup](01_RobotLaptopSetup/README.md) | Add RobotPy to your laptop with uv |
| 2 | [Your First Robot Project](02_FirstRobotProject/README.md) | Create a 2027 robot project from scratch with uv and understand each file |
| 3 | [The Robot Lifecycle](03_RobotLifecycle/README.md) | Explain when the `Init`, `Periodic` and `Exit` methods run |
| 4 | [Running the Simulator](04_Simulator/README.md) | Run robot code on your laptop without a robot, drive it with a controller or keyboard, and view NetworkTables |
| 5 | [Testing Robot Code](05_TestingRobotCode/README.md) | Run automatic tests and write your own |
| 6 | [Debugging Robot Code](06_DebuggingRobotCode/README.md) | Pause robot code with breakpoints while the simulator is running |
| 7 | [Deploying to the Robot](07_DeployToRobot/README.md) | Deploy your code to the SystemCore and drive with the FIRST Driver Station |

Coming from 2026? The [2026 → 2027 Name Cheat Sheet](cheatSheet2026to2027.md) lists the new names.

Extra: [PhotonVision](PhotonVision/README.md) covers setting up the robot's vision computer (this one isn't finished yet).

## Quick command cheat sheet

Run these in the VS Code terminal, **inside the folder that has `robot.py` in it**.

The uv commands are the same on every operating system.

| What it does | Command | Needs internet? | Needs robot? |
| -------------- | ---------- | ----------------- | -------------- |
| Installs the exact packages from `pyproject.toml` on your laptop | `uv sync` | **Yes** | No |
| Downloads the packages the **SystemCore** needs, so you can deploy without internet | `uv run robotpy sync --no-install` | **Yes** | No |
| Creates a new robot project (see Tutorial 2) | `uv run robotpy init` | No | No |
| Runs your code in the simulator | `uv run robotpy sim` | No | No |
| Runs automatic tests on your code | `uv run robotpy test` | No | No |
| Tests your code, then copies it to the SystemCore and starts it | `uv run robotpy deploy` | No | **Yes** |
| Adds a package | `uv add "<package>==<version>"`, and also add it to `[tool.robotpy]` | **Yes** | No |

> **Always go through `uv run`** (not `pip install` or `python -m robotpy`), so that every laptop uses the project's pinned versions.

## What every robot project folder contains

Each robot project is its own uv project, in the folder that has `robot.py`. RobotPy needs `pyproject.toml` right next to `robot.py`, so there is **no** single uv project for the whole repository.

```text
donn/
├── robot.py            your robot code
├── pyproject.toml      [project] = laptop packages (uv), [tool.robotpy] = SystemCore packages (RobotPy)
├── uv.lock             exact package versions, written by uv
├── .python-version     3.15
├── .gitignore          made by `robotpy init`
├── tests/              automatic tests (Tutorial 5)
└── .venv/              installed packages: NOT committed
```

[Tutorial 2](02_FirstRobotProject/README.md#what-are-these-files) explains each file and which ones to commit. The [sample project](../UserCode/donn/robot) shows these files.

> RobotPy 2027 uses `snake_case` names such as `teleop_periodic`. RobotPy 2026 and older used `camelCase` (`teleopPeriodic`), so code and search results from earlier seasons won't work without renaming. The `RobotCode/robotStructure` project is a historical RobotPy 2025 example; do not use it as the version reference for these lessons.

Stuck? Ask an experienced programming team member, a captain or a mentor. Everyone got stuck on this stuff the first time.
