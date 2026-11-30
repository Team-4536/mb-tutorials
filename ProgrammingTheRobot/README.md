# Programming the Robot

These tutorials take you from a brand new laptop through writing, testing and simulating Python robot code, then deploy it to the robot's **roboRIO**.

Our robot code is written in **Python** using **RobotPy**, the Python version of **WPILib** (the official FIRST Robotics Competition programming library). We write and run all of our code in **VS Code**. These tutorials use **RobotPy 2026** (currently `2026.2.2`); confirm the exact version with a mentor or the current team project before installing it.

## Before you start
You should have finished the **How to begin programming** tutorials first (at least Hello World through Defining A Function). You need to know what a variable, an `if` statement, a loop and a function are.

## Do these in order

| # | Tutorial | What you will be able to do at the end |
|---|----------|----------------------------------------|
| 1 | [Laptop Setup](01_LaptopSetup/laptopSetup.md) | Install Python 3.14, VS Code, Git and the team-pinned RobotPy |
| 2 | [Clone and Branch](02_CloneAndBranch/cloneAndBranch.md) | Get a copy of a team robot repository and make your own branch |
| 3 | [Your First Robot Project](03_FirstRobotProject/firstRobotProject.md) | Create a 2026 robot project from scratch and understand each file |
| 4 | [The Robot Lifecycle](04_RobotLifecycle/robotLifecycle.md) | Explain when the `Init`, `Periodic` and `Exit` methods run |
| 5 | [Running the Simulator](05_Simulator/simulator.md) | Run robot code on your laptop without a robot, drive it with a controller or keyboard, and view NetworkTables |
| 6 | [Testing Robot Code](06_TestingRobotCode/testingRobotCode.md) | Run automatic tests and write your own |
| 7 | [Debugging Robot Code](07_DebuggingRobotCode/debuggingRobotCode.md) | Pause robot code with breakpoints while the simulator is running |
| 8 | [Deploying to the Robot](08_DeployToRobot/deployToRobot.md) | Deploy your code to the roboRIO and drive with the FRC Driver Station |

## Quick command cheat sheet
Run these in the VS Code terminal, **inside the folder that has `robot.py` in it**. Use the same Python 3.14 installation you checked in Tutorial 1.

This cheat sheet uses `python3`; on Windows, replace it with `py -3.14`. The detailed tutorials use the Windows form `py -3.14`; on macOS/Linux, replace that prefix with `python3`. In all cases, confirm the command selects Python 3.14.

| Command | What it does | Needs internet? | Needs robot? |
|---------|--------------|-----------------|--------------|
| `python3 -m robotpy init` | Creates a new empty robot project | No | No |
| `python3 -m robotpy sync` | Installs the exact packages listed in `pyproject.toml` and downloads the ones the roboRIO needs | **Yes** | No |
| `python3 -m robotpy sim` | Runs your code in the simulator | No | No |
| `python3 -m robotpy test` | Runs automatic tests on your code | No | No |
| `python3 -m robotpy deploy` | Tests your code, then copies it to the roboRIO and starts it | No | **Yes** |

> RobotPy 2026 uses `camelCase` names such as `teleopPeriodic`. The tutorials use those names from the start. The `RobotCode/robotPeriodicAndInit` project is a historical RobotPy 2025 example; do not use it as the version reference for these lessons.

> RobotPy 2027 (for the new Systemcore robot computer) is still prerelease. These tutorials will move to 2027 after the 2026 season ends; until then, stay on the 2026 version pinned by the team project.

Stuck? Ask an experienced programming team member, a captain or a mentor. Everyone got stuck on this stuff the first time.
