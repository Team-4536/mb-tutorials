# Subsystem Example Project

A robot project that splits the code into **subsystems**, one for each part of the robot. [The Robot Lifecycle](../../../03_ProgrammingTheRobot/03_RobotLifecycle/README.md#how-the-minutebots-code-is-organized-subsystems) walks through it.

> This is a **RobotPy 2025** example. Read it, but don't sync or run it.

| Item | What it is |
| ------ | ------------ |
| `robot.py` | The robot class. It creates the subsystems and calls them in each mode |
| `subsystemManager.py` | Holds every subsystem and calls them together |
| [subsystems](subsystems/README.md) | One file for each subsystem, plus what they share |
| `physics.py` | Moves the robot on the simulator's field |
| `conftest.py` | Setup for automatic tests |
| `pyproject.toml` | The RobotPy version and packages |
