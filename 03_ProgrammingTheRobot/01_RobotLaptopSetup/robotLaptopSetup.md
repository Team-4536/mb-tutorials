# 1. Robot Laptop Setup (2027)

In this tutorial you will add the robot tools to a laptop that already runs Python, so that you can write, test and simulate MinuteBots robot code with RobotPy 2027.

## Goal

By the end you will have RobotPy working on your laptop, using **uv**, which you installed in [Laptop Setup](../../01_LaptopSetup/laptopSetup.md).

## Prerequisites

* [Laptop Setup](../../01_LaptopSetup/laptopSetup.md): Git, VS Code with the Python extension, and Python 3.15 (with uv). The same internet and administrator password notes apply here.

> **Team laptops:** many of these steps may already be done. Do the **"Check it"** step first where there is one. If it works, skip to the next section.

***

## How uv runs robot code

uv installs RobotPy with `uv add` / `uv sync`, into each project's own `.venv` folder. Every robot command starts with `uv run`, like this:

```bash
uv run robotpy sim
```

***

## Step 1. Install the Microsoft Visual C++ Redistributable (Windows only)

RobotPy uses some code written in C++, and Windows needs this package to run it. If it is missing, you will get confusing `DLL load failed` errors later.

1. Download **vc_redist.x64.exe** from [Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe).
1. Run it. If it says it is already installed, that's fine. Click close.

On macOS and Linux, skip this step.

***

## Step 2. RobotPy with uv

### How uv works in a robot project

uv gives **every robot project its own private copy** of Python packages, called a **virtual environment** (a `.venv` folder next to `robot.py`). The exact versions are saved in the project's files, so every laptop on the team runs the same ones. You will make those files, and learn what each one is for, in [Tutorial 2](../02_FirstRobotProject/firstRobotProject.md#what-are-these-files).

Every robot command starts with `uv run`, for example `uv run robotpy sim`. `uv run` checks that the project's `.venv` is up to date, fixes it if not, and then runs the command. You never need to "activate" anything, and you don't use `pip` or `sudo`.

### Check that RobotPy runs

With uv, you don't install RobotPy on the laptop in general. Each robot project installs its own copy, at the exact version written in its `pyproject.toml` (the team uses `2027.0.0a8`; ask a mentor if that has changed).

To prove RobotPy works on this laptop, have uv run it once in a temporary environment:

```bash
uvx --python 3.15 --from "robotpy==2027.0.0a8" robotpy --help
```

The first time, this downloads a lot of packages, so it can take a few minutes. You should see a list of commands that includes `init`, `sim`, `sync`, `test` and `deploy`. You may also see a `warning:` that the `robotpy` command comes from the `robotpy-cli` package. That's normal, so ignore it.

> `uvx` runs a tool once without adding it to any project. We only use it for this check. In a robot project, always use `uv run robotpy ...`.

Later, when a robot project has a `.venv` folder, you will point VS Code at it (see [Tutorial 2](../02_FirstRobotProject/firstRobotProject.md)) so that VS Code knows about the RobotPy packages.

## Step 3. Driver Station software

You do not need a Driver Station to run the simulator.

To drive the real robot in [Tutorial 7](../07_DeployToRobot/deployToRobot.md), you need the **FIRST Driver Station**. It is new for 2027 and replaces the NI FRC Driver Station, which does not work with SystemCore. Download it from the [FIRST Driver Station releases](https://github.com/wpilibsuite/FirstDriverStation-Public/releases/latest) and follow its [setup notes](https://github.com/wpilibsuite/FirstDriverStation-Public#readme). It runs on Windows, macOS and Linux, but only Windows will work with the field system at competitions. Ask a mentor before installing it, and ask which version matches the robot.

***

## Common problems

| What you see | What to try |
| -------------- | ------------- |
| `uv` not found, or Python isn't 3.15 | Go back to [Laptop Setup](../../01_LaptopSetup/laptopSetup.md#common-problems). |
| `DLL load failed` on Windows | Install the Visual C++ Redistributable (Step 1). |
| uv picked a different Python version | Run `uv python install 3.15`. In a robot project, check that `.python-version` says `3.15`. |
| No matching version of `robotpy` on macOS or Linux | RobotPy 2027 needs macOS 13 or newer, or a Linux as new as Ubuntu 24.04. |
| You used `pip install robotpy` in the past and now use uv | That's OK. uv projects ignore it. Use `uv run robotpy ...` from now on. |

***

## Challenge

Show a mentor or captain a terminal that has the output of this command:

```bash
uvx --python 3.15 --from "robotpy==2027.0.0a8" robotpy --help
```

**Next:** [2. Your First Robot Project](../02_FirstRobotProject/firstRobotProject.md)
