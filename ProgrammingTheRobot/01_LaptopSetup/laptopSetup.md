# 1. Laptop Setup for 2026 Robot Programming
In this tutorial you will check the tools needed to write, test and simulate MinuteBots robot code with RobotPy 2026.

## Goal
By the end you will have **uv**, Python 3.14, VS Code and Git installed, and you will have proved that RobotPy runs.

## Prerequisites
* A computer running Windows, macOS or Linux. Update it first (Windows users: see [Updating Laptops](../../How%20to%20begin%20programming/Updating%20laptops/Updatinglaptops.md)).
* An internet connection (the MinuteBots wifi is fine, but **not** the robot's wifi, because the robot has no internet)
* Ask a mentor first if the laptop needs an administrator password to install programs

> **Team laptops:** many of these steps may already be done. Do the **"Check it"** step in each section first. If it works, skip to the next section.

***
## How we manage Python: uv
We use **[uv](https://docs.astral.sh/uv/)** to manage Python and RobotPy. You do **not** install RobotPy with `pip`, and you do not type `python` or `py` to run robot code.

uv gives **every robot project its own private copy** of Python packages, called a **virtual environment** (a `.venv` folder next to `robot.py`). The exact versions are written down in the project's files, so every laptop on the team runs the same versions:

| File | What it is | Commit it to Git? |
|------|------------|-------------------|
| `pyproject.toml` | The project's "shopping list": Python version and packages | **Yes** |
| `uv.lock` | The exact version of every package uv installed. uv writes it for you | **Yes** |
| `.python-version` | Which Python version this project uses (`3.14`) | **Yes** |
| `.venv/` | The installed packages. uv rebuilds it any time | **No** |

You will make these files in [Tutorial 3](../03_FirstRobotProject/firstRobotProject.md). In this tutorial you only install the tools.

Every robot command starts with `uv run`, for example `uv run robotpy sim`. `uv run` checks that the project's `.venv` matches `uv.lock`, fixes it if not, and then runs the command. You never need to "activate" anything.

***
## Step 1. Install uv

### Check it
Open a terminal and type:
```
uv --version
```
If you see something like `uv 0.x.y`, skip to Step 2.

### Install it
**Windows** (in PowerShell):
```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS or Linux:**
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Close the terminal, open a **new** one and run `uv --version` again. If the command is still not found, ask a mentor to check that uv's folder is on your `PATH`.

> **Already have uv?** Run `uv self update` once at the start of the season to get the latest version.

***
## Step 2. Install Python 3.14 with uv

### Check it
```
uv python find 3.14
```
If it prints the path to a Python 3.14 program, skip to Step 3.

### Install it
```
uv python install 3.14
```
uv downloads its own copy of Python 3.14. It doesn't change any other Python already on the laptop, and you don't need the python.org installer.

> **Why 3.14?** RobotPy contains compiled libraries, so each RobotPy release supports only certain Python versions. RobotPy `2026.2.2` puts Python **3.14** on the roboRIO, so we use 3.14 on our laptops too. Each robot project pins this in its `.python-version` file, and uv uses it automatically.

***
## Step 3. Install the Microsoft Visual C++ Redistributable (Windows only)
RobotPy uses some code written in C++, and Windows needs this package to run it. If it is missing, you will get confusing `DLL load failed` errors later.

1. Download **vc_redist.x64.exe** from [Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe).
1. Run it. If it says it is already installed, that's fine. Click close.

On macOS and Linux, skip this step.

***
## Step 4. Install Git

### Check it
In the terminal type:
```
git --version
```
If you see something like `git version 2.x`, skip to Step 5.

### Install it
* **Windows:** download Git for Windows from [git-scm.com](https://git-scm.com/download/win), run the installer and accept the defaults.
* **macOS:** install Git from [git-scm.com](https://git-scm.com/download/mac) or install Apple's Command Line Tools.
* **Linux:** install Git using your distribution's package manager.

Open a **new** terminal and run `git --version` again.

***
## Step 5. Install VS Code and the Python extension

### Check it
Look for **Visual Studio Code** in the Start menu, Applications folder or app launcher. (VS Code is the blue icon. "Visual Studio" with a purple icon is a different program.)

### Install it
1. Download the installer for your operating system from [code.visualstudio.com](https://code.visualstudio.com/).
1. On Windows, run the installer. On the "Select Additional Tasks" screen, check **"Add to PATH"** and **"Add 'Open with Code' action"** for files and folders. On macOS, move VS Code to Applications, then use the Command Palette to run **Shell Command: Install 'code' command in PATH**. On Linux, use the package for your distribution.
1. Open a new terminal and run `code --version` to confirm the command works.

### Add the Python extension
1. Open VS Code.
1. Click the **Extensions** icon on the left side bar (it looks like four squares) or press **CTRL-SHIFT-X** (Windows/Linux) or **CMD-SHIFT-X** (macOS).
1. Search for `Python` and install the one made by **Microsoft**. It also installs **Pylance** and **Python Debugger**, which we use later.

Later, when a robot project has a `.venv` folder, you will point VS Code at it (see [Tutorial 3](../03_FirstRobotProject/firstRobotProject.md)) so that VS Code knows about the RobotPy packages.

***
## Step 6. Check that RobotPy runs
You don't install RobotPy on the laptop in general. Each robot project installs its own copy with uv, at the exact version written in its `pyproject.toml` (the team uses `2026.2.2`; ask a mentor if that has changed).

To prove RobotPy works on this laptop, have uv run it once in a temporary environment:
```
uvx --python 3.14 --from "robotpy==2026.2.2" robotpy --help
```
The first time, this downloads a lot of packages, so it can take a few minutes. You should see a list of commands that includes `init`, `sim`, `sync`, `test` and `deploy`. You may also see a `warning:` that the `robotpy` command comes from the `robotpy-cli` package. That's normal, so ignore it.

> `uvx` runs a tool once without adding it to any project. We only use it for this check. In a robot project, always use `uv run robotpy ...`.

***
## Step 7. Driver Station software
You do not need a Driver Station to run the simulator.

To drive the real robot in [Tutorial 8](../08_DeployToRobot/deployToRobot.md), you need the NI **FRC Driver Station**, which comes with the **2026 FRC Game Tools**. It runs only on Windows. Ask a mentor before installing it; team laptops usually already have it.

***
## Mac and Linux notes
* Skip the Microsoft Visual C++ Redistributable step.
* The uv commands are the same on every operating system.
* Don't use `sudo` with uv, and don't install RobotPy into the operating system's Python with `pip`. uv keeps everything in each project's `.venv`.
* The FRC Driver Station runs only on Windows. You can write, test and simulate code on macOS or Linux, but use a Windows laptop to drive the real robot.

***
## Common problems
| What you see | What to try |
|--------------|-------------|
| `uv: command not found` / `'uv' is not recognized` | Close **all** terminals and VS Code, then open them again. If it still fails, run the Step 1 install again. |
| `DLL load failed` on Windows | Install the Visual C++ Redistributable (Step 3). |
| uv picked a different Python version | Run `uv python install 3.14`. In a robot project, check that `.python-version` says `3.14`. |
| You used `pip install robotpy` in the past | That's OK. uv projects ignore it. Use `uv run robotpy ...` from now on. |

***
## Challenge
Show a mentor or captain a terminal that has the output of these commands:
```
uv --version
uv python find 3.14
git --version
code --version
uvx --python 3.14 --from "robotpy==2026.2.2" robotpy --help
```

**Next:** [2. Clone and Branch](../02_CloneAndBranch/cloneAndBranch.md)
