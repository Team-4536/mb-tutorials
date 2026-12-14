# 3. Your First 2026 Robot Project

In this tutorial you will create a RobotPy 2026 project from nothing and
learn what each file in it does.

## Goal

By the end you will have a working robot project that you made yourself,
and you will know what `robot.py`, `pyproject.toml` and `.gitignore` are
for (plus `uv.lock` and `.python-version` if you use uv).

## Prerequisites

* [2. Clone and Branch](../02_CloneAndBranch/cloneAndBranch.md). You should
  be on your own branch of **mb-tutorials**.
* Your laptop set up as described in
  [Tutorial 1](../01_RobotLaptopSetup/robotLaptopSetup.md), with either the uv
  setup or the standard setup. Ask a mentor for the team's exact RobotPy
  version (these tutorials use `2026.2.2`).
* Know what a **class** is. If you don't, that's OK. Read the
  "What is a class?" box below.

***

## Step 1. Make a folder for your project

1. In VS Code, in the **Explorer** (top icon on the left), navigate to the
   `03_ProgrammingTheRobot` folder and find the `UserChallenges` subfolder.
   If `UserChallenges` doesn't exist, create it there.
2. Inside `UserChallenges`, create a new folder named after yourself (for example,
   `donn`).
3. Open a terminal (**Terminal --> New Terminal**) and move into that
   folder with `cd`:

   ```powershell
   cd 03_ProgrammingTheRobot/UserChallenges/donn
   ```

   (Replace `donn` with your name.)
> **The #1 mistake:** robot commands only work when your terminal is
> **inside the folder that has `robot.py`**. If a command says it can't
> find `robot.py`, check where you are with `pwd` and use `cd` to get to
> the right folder.

***

## Which setup are you using?

Follow **Path A** if you set up your laptop with uv in
[Tutorial 1](../01_RobotLaptopSetup/robotLaptopSetup.md) (Step 2A), or **Path B**
if you used the standard setup (Step 2B). Both paths end with the same
`robot.py`, so from [Step 5](#step-5-write-your-robot) on everyone does
the same thing.

***

## Path A: uv

### Step 2A. Create the uv project

Run these three commands, one at a time, in your folder. Replace
`donn-robot` with your own name (use only lowercase letters, numbers and
`-`), and `2026.2.2` with the team's exact RobotPy version if a mentor
gave you a different one:

```powershell
uv init --bare --name donn-robot --python 3.14
uv python pin 3.14
uv add "robotpy==2026.2.2"
```

* `uv init --bare` creates `pyproject.toml`.
* `uv python pin 3.14` creates `.python-version`, so this project always
  uses Python 3.14.
* `uv add` adds RobotPy to `pyproject.toml`, creates the `.venv` folder,
  installs RobotPy into it and writes `uv.lock`. The first time takes a
  few minutes.

### Step 3A. Create the robot files

```powershell
uv run robotpy init
```

You should see:

```text
INFO : init : Created empty ...\robot.py
INFO : init : Created ...\.gitignore
```

(`robotpy init` doesn't change `pyproject.toml` because uv already made it.)

### Step 4A. Tell RobotPy what the robot needs

RobotPy reads its own `[tool.robotpy]` section of `pyproject.toml` to
decide what to install **on the roboRIO**. uv doesn't make this section,
so you add it. Open `pyproject.toml` and paste this at the bottom:

```toml
[tool.robotpy]
# Must match the robotpy version in [project] dependencies above
robotpy_version = "2026.2.2"
components = []
requires = []
```

Then, while you are on the internet, run:

```powershell
uv run robotpy sync --no-install
```

This downloads the files the **roboRIO** will need, so you can deploy
later without internet. `--no-install` tells RobotPy not to install
anything on your laptop, because uv already did that.

> If you forget Step 4A, `sync` and `deploy` stop with
> `pyproject.toml must have [tool.robotpy] section`.

**Now skip to [What are these files?](#what-are-these-files)**

***

## Path B: standard

On macOS/Linux, use `python3 -m robotpy` instead of `py -3.14 -m robotpy`
in every command below (on Linux, with your virtual environment active,
`python -m robotpy`).

### Step 2B. Create the project

```powershell
py -3.14 -m robotpy init
```

You should see:

```text
INFO : init : Created empty ...\robot.py
INFO : init : Created ...\pyproject.toml
INFO : init : Created ...\.gitignore
```

### Step 3B. Check and install the right RobotPy version

Open `pyproject.toml` and check `robotpy_version`. It must match the exact
version the team is using. `robotpy init` writes the version of the
RobotPy command you installed, so correct it if it does not match the
mentor's version.

Use the RobotPy 2026.2.2 version approved for this tutorial:

```toml
robotpy_version = "2026.2.2"
```

Then run:

```powershell
py -3.14 -m robotpy sync
```

`sync` reads `pyproject.toml` and does two things:

1. It installs the exact RobotPy version (and any extra packages) **on your
   laptop**.
2. It downloads the files the **roboRIO** will need, so you can deploy
   later without internet.

> Run `sync` again any time `pyproject.toml` changes and whenever you
> start working on a different robot project; it needs internet.

***

## What are these files?

### `pyproject.toml`: the shopping list

**Standard setup:** the important part is the `[tool.robotpy]` section:

```toml
[tool.robotpy]

# Version of RobotPy this project depends on; replace with the team's exact pin
robotpy_version = "2026.2.2"

# Which optional robotpy components should be installed?
components = [
    # "commands2",
    # "sim",
]

# Other pip packages to install, such as vendor packages
requires = []
```

* `robotpy_version` is the version of RobotPy the robot runs. **Everyone
  on the team should use the same one.**
* `components` are optional RobotPy add-ons, such as `"commands2"`.
* `requires` is for other packages the robot needs, such as vendor
  libraries for motor controllers. Ask a mentor which ones belong here.

To add a package, add it to `components` or `requires`, then run
`py -3.14 -m robotpy sync` again.

**uv setup:** your file has a `[project]` section too. It should look
like this:

```toml
[project]
name = "donn-robot"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = [
    "robotpy==2026.2.2",
]

[tool.robotpy]
# Must match the robotpy version in [project] dependencies above
robotpy_version = "2026.2.2"
components = []
requires = []
```

It has two parts, for two different computers:

| Section | Used by | For which computer |
|---------|---------|--------------------|
| `[project]` | **uv** | Your **laptop** (`uv run`, the simulator and tests) |
| `[tool.robotpy]` | **RobotPy** (`sync`, `deploy`) | The **roboRIO** |

**Both sections must list the same packages and versions**, or the code
that passes tests on your laptop might crash on the robot. To add a
package, change **both** sections. For example, to add the commands2
component:

1. `uv add "robotpy[commands2]==2026.2.2"` (updates `[project]` and
   `uv.lock`)
1. Add `"commands2"` to `components` in `[tool.robotpy]`
1. `uv run robotpy sync --no-install` (downloads it for the roboRIO)

For a vendor library, use `uv add "<package>==<version>"` and add the
same `"<package>==<version>"` to `requires`.

To change the RobotPy version, change `robotpy_version` **and** run
`uv add "robotpy==<new version>"`.

### `.gitignore`: files Git should NOT save

It lists files that are created automatically when you run code, like
`__pycache__` folders, `.venv` and simulator settings. We don't commit
those.

### uv setup only: `uv.lock`, `.python-version` and `.venv`

* **`uv.lock`** lists the exact version of every package in `.venv`, so
  every laptop gets the same versions. uv writes it; never edit it by
  hand. **Commit it** whenever it changes.
* **`.python-version`** contains `3.14`. uv reads it to choose Python.
  Commit it.
* **`.venv`** holds the packages uv installed for this project. It is big
  and different on each laptop, so it is **never** committed (the
  `.gitignore` already skips it). If it ever gets broken, delete the
  `.venv` folder and run `uv sync` to rebuild it.

### uv setup only: point VS Code at the project's `.venv`

So that VS Code understands `import wpilib` (and the debugger in
[Tutorial 7](../07_DebuggingRobotCode/debuggingRobotCode.md) works):

1. Open `robot.py`.
1. Press **CTRL-SHIFT-P** (**CMD-SHIFT-P** on macOS) and run
   **Python: Select Interpreter**.
1. Choose the one in your project's `.venv` folder. If it isn't listed,
   choose **Enter interpreter path...** and pick
   `.venv\Scripts\python.exe` (Windows) or `.venv/bin/python`
   (macOS/Linux) inside your project folder.

(Standard setup: keep the Python 3.14 interpreter you selected in
Tutorial 1.)

### `robot.py`: your robot

Right now it just says `# TODO: insert robot code here`. Let's fix that.

***

## Step 5. Write your robot

> **What is a class?** A class is a blueprint for an object.
> `class MyRobot(wpilib.TimedRobot):` means "MyRobot is a kind of
> TimedRobot". WPILib already wrote the timing and Driver Station
> integration. We fill in the methods we care about. `__init__` sets up
> the robot object; `self` lets us remember things between method calls,
> like `self.timer`.

Replace everything in `robot.py` with:

```python
import ntcore
import wpilib


class MyRobot(wpilib.TimedRobot):
    def __init__(self) -> None:
        super().__init__()
        self.timer = wpilib.Timer()
        table = ntcore.NetworkTableInstance.getDefault().getTable("Tutorial")
        self.teleop_seconds = table.getDoubleTopic("Teleop Seconds").publish()

    def teleopInit(self) -> None:
        print("Teleop started")
        self.timer.restart()

    def teleopPeriodic(self) -> None:
        self.teleop_seconds.set(self.timer.get())
```

What it does:

* `import wpilib` loads the FRC library.
* `__init__` runs when WPILib creates the robot object.
  `super().__init__()` must be first.
* `teleopInit` runs once each time teleop starts. It restarts the timer at
  0.
* `teleopPeriodic` runs about 50 times a second while teleop is enabled.
  It publishes the timer value under the `Tutorial` NetworkTables table.
* RobotPy 2026.2.2 uses camelCase names for these `TimedRobot` lifecycle methods.

(You'll learn exactly when every method runs in the next tutorial.)

## Step 6. Run it

**uv:**

```powershell
uv run robotpy sim
```

**Standard:**

```powershell
py -3.14 -m robotpy sim
```

A simulator window opens. You will learn to use it in
[Tutorial 5](../05_Simulator/simulator.md). For now, close the window (or
click in the terminal and press **CTRL-C**) to stop the robot.

***

## Challenge

1. Change the message in `teleopInit` to include your name.
1. Add a `teleopExit` method that prints `Teleop is over!`:
   `def teleopExit(self) -> None:`.
1. Run the simulator, then commit and push `robot.py`, `pyproject.toml`
   and `.gitignore` on your branch. With uv, also commit `uv.lock` and
   `.python-version`, and check that `.venv` is **not** in the list of
   changes.

> **Working on someone else's robot project** (for example after cloning
> the team's robot code)? You don't run `init`. Just `cd` into the folder
> with `robot.py` and, while on the internet, run:
>
> * **uv:** `uv sync`. uv reads `pyproject.toml`, `uv.lock` and
>   `.python-version` and builds a `.venv` that matches everyone else's.
> * **Standard:** `py -3.14 -m robotpy sync`. It installs the versions in
>   `[tool.robotpy]` on your laptop.

**Next:** [4. The Robot Lifecycle](../04_RobotLifecycle/robotLifecycle.md)
