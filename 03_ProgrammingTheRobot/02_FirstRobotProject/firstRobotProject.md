# 2. Your First 2027 Robot Project

In this tutorial you will create a RobotPy 2027 project from nothing and
learn what each file in it does.

## Goal

By the end you will have a working robot project that you made yourself,
and you will know what `robot.py`, `pyproject.toml` and `.gitignore` are
for (plus `uv.lock` and `.python-version`).

## Prerequisites

* [Clone and Branch](../../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md). You should
  have **mb-tutorials** cloned and know how to commit, push and open a pull request.
* Your laptop set up as described in
  [Tutorial 1](../01_RobotLaptopSetup/robotLaptopSetup.md), with uv. Ask a mentor for the team's exact RobotPy
  version (these tutorials use `2027.0.0a8`).
* Know what a **class** is. If you don't, that's OK. Read the
  "What is a class?" box below.

***

## Step 1. Make a new branch

Tutorials 2 to 6 all build on the same robot project, so they share **one** branch. You make it now, and you open the pull request at the end of Tutorial 6.

1. Switch to `main` and pull, so you have the newest code. If your last pull request has been merged, also delete that old branch, as in [Clone and Branch](../../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md#step-6-open-a-pull-request). If it hasn't been merged yet, leave the old branch alone.
1. Look at the bottom left of VS Code. It should say `main`. If it doesn't, click it and choose `main`, then click **Sync Changes**.
1. Make a new branch named `yourName-robot` and publish it. Use the same steps as before: [Make your own branch](../../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md#step-2-make-your-own-branch).
1. Check that the bottom left now says `yourName-robot`.

> Need the commands? See [Create a branch](../../Helpers/gitHelper.md#4-create-a-branch) in the Git Helper.

***

## Step 2. Make a folder for your project

1. In VS Code, in the **Explorer** (top icon on the left), open the
   `UserCode` folder at the top of the repo.
2. Find the folder named after yourself (for example, `donn`). You made it in
   [Clone and Branch](../../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md). If it isn't
   there, create it now. Inside it, create a new folder named `robot`. Your
   Python practice files are in `pythonBasics`, next to it.
3. Open a terminal (**Terminal --> New Terminal**) and move into that
   folder with `cd`:

   ```powershell
   cd UserCode/donn/robot
   ```

   (Replace `donn` with your name.)

> **The #1 mistake:** robot commands only work when your terminal is
> **inside the folder that has `robot.py`**. If a command says it can't
> find `robot.py`, check where you are with `pwd` and use `cd` to get to
> the right folder.

***

## Step 3. Create the uv project

Run these three commands, one at a time, in your folder. Replace
`donn-robot` with your own name (use only lowercase letters, numbers and
`-`), and `2027.0.0a8` with the team's exact RobotPy version if a mentor
gave you a different one:

```powershell
uv init --bare --name donn-robot --python 3.15
uv python pin 3.15
uv add "robotpy==2027.0.0a8"
```

* `uv init --bare` creates `pyproject.toml`.
* `uv python pin 3.15` creates `.python-version`, so this project always
  uses Python 3.15.
* `uv add` adds RobotPy to `pyproject.toml`, creates the `.venv` folder,
  installs RobotPy into it and writes `uv.lock`. The first time takes a
  few minutes.

## Step 4. Create the robot files

```powershell
uv run robotpy init
```

You should see:

```text
INFO : init : Created empty ...\robot.py
INFO : init : Created ...\.gitignore
```

(`robotpy init` doesn't change `pyproject.toml` because uv already made it.)

## Step 5. Tell RobotPy what the robot needs

RobotPy reads its own `[tool.robotpy]` section of `pyproject.toml` to
decide what to install **on the SystemCore**. uv doesn't make this section,
so you add it. Open `pyproject.toml` and paste this at the bottom:

```toml
[tool.robotpy]
# Must match the robotpy version in [project] dependencies above
robotpy_version = "2027.0.0a8"
components = []
requires = []
```

Then, while you are on the internet, run:

```powershell
uv run robotpy sync --no-install
```

If it asks to update `robotpy_version` to a newer version, answer **n** (the team changes versions together).

This downloads the files the **SystemCore** will need, so you can deploy
later without internet. `--no-install` tells RobotPy not to install
anything on your laptop, because uv already did that.

> If you forget Step 5, `sync` and `deploy` stop with
> `pyproject.toml must have [tool.robotpy] section`.

## What are these files?

### `pyproject.toml`: the shopping list

Your file has two sections. It should look like this:

```toml
[project]
name = "donn-robot"
version = "0.1.0"
requires-python = ">=3.15"
dependencies = [
    "robotpy==2027.0.0a8",
]

[tool.robotpy]
# Must match the robotpy version in [project] dependencies above
robotpy_version = "2027.0.0a8"
components = []
requires = []
```

It has two parts, for two different computers:

| Section | Used by | For which computer |
| --------- | --------- | -------------------- |
| `[project]` | **uv** | Your **laptop** (`uv run`, the simulator and tests) |
| `[tool.robotpy]` | **RobotPy** (`sync`, `deploy`) | The **SystemCore** |

* `robotpy_version` is the version of RobotPy the robot runs. **Everyone
  on the team should use the same one.**
* `components` are optional RobotPy add-ons, such as `"commands2"`.
* `requires` is for other packages the robot needs, such as vendor
  libraries for motor controllers. Ask a mentor which ones belong here.

**Both sections must list the same packages and versions**, or the code
that passes tests on your laptop might crash on the robot. To add a
package, change **both** sections. For example, to add the commands2
component:

1. `uv add "robotpy[commands2]==2027.0.0a8"` (updates `[project]` and
   `uv.lock`)
1. Add `"commands2"` to `components` in `[tool.robotpy]`
1. `uv run robotpy sync --no-install` (downloads it for the SystemCore)

For a vendor library, use `uv add "<package>==<version>"` and add the
same `"<package>==<version>"` to `requires`.

To change the RobotPy version, change `robotpy_version` **and** run
`uv add "robotpy==<new version>"`.

### `.gitignore`: files Git should NOT save

It lists files that are created automatically when you run code, like
`__pycache__` folders, `.venv` and simulator settings. We don't commit
those.

### `uv.lock`, `.python-version` and `.venv`

* **`uv.lock`** lists the exact version of every package in `.venv`, so
  every laptop gets the same versions. uv writes it; never edit it by
  hand. **Commit it** whenever it changes.
* **`.python-version`** contains `3.15`. uv reads it to choose Python.
  Commit it.
* **`.venv`** holds the packages uv installed for this project. It is big
  and different on each laptop, so it is **never** committed (the
  `.gitignore` already skips it). If it ever gets broken, delete the
  `.venv` folder and run `uv sync` to rebuild it.

### Point VS Code at the project's `.venv`

So that VS Code understands `import wpilib` (and the debugger in
[Tutorial 6](../06_DebuggingRobotCode/debuggingRobotCode.md) works):

1. Open `robot.py`.
1. Press **CTRL-SHIFT-P** (**CMD-SHIFT-P** on macOS) and run
   **Python: Select Interpreter**.
1. Choose the one in your project's `.venv` folder. If it isn't listed,
   choose **Enter interpreter path...** and pick
   `.venv\Scripts\python.exe` (Windows) or `.venv/bin/python`
   (macOS/Linux) inside your project folder.

### `robot.py`: your robot

Right now it just says `# TODO: insert robot code here`. Let's fix that.

***

## Step 6. Write your robot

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
        table = ntcore.NetworkTableInstance.get_default().get_table("Tutorial")
        self.teleop_seconds = table.get_double_topic("Teleop Seconds").publish()

    def teleop_init(self) -> None:
        print("Teleop started")
        self.timer.restart()

    def teleop_periodic(self) -> None:
        self.teleop_seconds.set(self.timer.get())
```

What it does:

* `import wpilib` loads the FRC library.
* `__init__` runs when WPILib creates the robot object.
  `super().__init__()` must be first.
* `teleop_init` runs once each time teleop starts. It restarts the timer at
  0.
* `teleop_periodic` runs about 50 times a second while teleop is enabled.
  It publishes the timer value under the `Tutorial` NetworkTables table.
* RobotPy 2027 uses `snake_case` names for these `TimedRobot` lifecycle methods (2026 used `camelCase`).

(You'll learn exactly when every method runs in the next tutorial.)

## Step 7. Run it

```powershell
uv run robotpy sim
```

A simulator window opens. You will learn to use it in
[Tutorial 4](../04_Simulator/simulator.md). For now, close the window (or
click in the terminal and press **CTRL-C**) to stop the robot.

***

## Challenge

1. Change the message in `teleop_init` to include your name.
1. Add a `teleop_exit` method that prints `Teleop is over!`:
   `def teleop_exit(self) -> None:`.
1. Run the simulator, then commit and push `robot.py`, `pyproject.toml`
   and `.gitignore` on your branch. Also commit `uv.lock` and
   `.python-version`, and check that `.venv` is **not** in the list of
   changes.
1. **Keep your `yourName-robot` branch.** You will keep working on it through Tutorial 6, and open one pull request at the end of Tutorial 6.

> **Working on someone else's robot project** (for example after cloning
> the team's robot code)? You don't run `init`. Just `cd` into the folder
> with `robot.py` and, while on the internet, run `uv sync`.
> uv reads `pyproject.toml`, `uv.lock` and
> `.python-version` and builds a `.venv` that matches everyone else's.

**Next:** [3. The Robot Lifecycle](../03_RobotLifecycle/robotLifecycle.md)
