# 1. Laptop Setup for 2026 Robot Programming
In this tutorial you will check the tools needed to write, test and simulate MinuteBots robot code with RobotPy 2026.

## Goal
By the end you will have Python 3.14, VS Code, Git and RobotPy working on your laptop, set up one of two ways: **with uv** or **the standard way** (with `pip`).

## Prerequisites
* A computer running Windows, macOS or Linux. Update it first (Windows users: see [Updating Laptops](../../How%20to%20begin%20programming/Updating%20laptops/Updatinglaptops.md)).
* An internet connection (the MinuteBots wifi is fine, but **not** the robot's wifi, because the robot has no internet)
* Ask a mentor first if the laptop needs an administrator password to install programs

> **Team laptops:** many of these steps may already be done. Do the **"Check it"** step in each section first. If it works, skip to the next section.

***
## Choose your setup: uv or standard
There are two ways to install Python and RobotPy. Both run the same robot code. **Pick one and use it for every tutorial.** Ask a mentor if you aren't sure which one your laptop uses.

| | **uv setup** | **Standard setup** |
|---|---|---|
| Installs Python with | `uv python install 3.14` | The installer from python.org (or Linux packages) |
| Installs RobotPy with | `uv add` / `uv sync`, into each project's own `.venv` folder | `pip install`, into the laptop's Python 3.14 |
| Runs robot commands with | `uv run robotpy sim` | `py -3.14 -m robotpy sim` (Windows) or `python3 -m robotpy sim` (macOS/Linux) |
| Good for | Keeping every laptop on exactly the same package versions | Laptops that already have Python and RobotPy installed |

In the later tutorials, every command is shown both ways, like this:

**uv:**
```
uv run robotpy sim
```

**Standard:**
```
py -3.14 -m robotpy sim
```
On macOS and Linux, the standard commands start with `python3 -m robotpy` instead of `py -3.14 -m robotpy`. (On Linux, with your virtual environment active, it's `python -m robotpy`.)

Do Steps 1–3 whichever setup you pick. Then do **Step 4A** (uv) **or** **Step 4B** (standard), not both.

***
## Step 1. Install the Microsoft Visual C++ Redistributable (Windows only)
RobotPy uses some code written in C++, and Windows needs this package to run it. If it is missing, you will get confusing `DLL load failed` errors later.

1. Download **vc_redist.x64.exe** from [Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe).
1. Run it. If it says it is already installed, that's fine. Click close.

On macOS and Linux, skip this step.

***
## Step 2. Install Git

### Check it
In the terminal type:
```
git --version
```
If you see something like `git version 2.x`, skip to Step 3.

### Install it
* **Windows:** download Git for Windows from [git-scm.com](https://git-scm.com/download/win), run the installer and accept the defaults.
* **macOS:** install Git from [git-scm.com](https://git-scm.com/download/mac) or install Apple's Command Line Tools.
* **Linux:** install Git using your distribution's package manager.

Open a **new** terminal and run `git --version` again.

***
## Step 3. Install VS Code and the Python extension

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

***
## Step 4A. Python and RobotPy with uv
*Skip to [Step 4B](#step-4b-python-and-robotpy-the-standard-way) if you picked the standard setup.*

### How uv works
**[uv](https://docs.astral.sh/uv/)** gives **every robot project its own private copy** of Python packages, called a **virtual environment** (a `.venv` folder next to `robot.py`). The exact versions are written down in the project's files, so every laptop on the team runs the same versions:

| File | What it is | Commit it to Git? |
|------|------------|-------------------|
| `pyproject.toml` | The project's "shopping list": Python version and packages | **Yes** |
| `uv.lock` | The exact version of every package uv installed. uv writes it for you | **Yes** |
| `.python-version` | Which Python version this project uses (`3.14`) | **Yes** |
| `.venv/` | The installed packages. uv rebuilds it any time | **No** |

You will make these files in [Tutorial 3](../03_FirstRobotProject/firstRobotProject.md). In this step you only install the tools.

Every robot command starts with `uv run`, for example `uv run robotpy sim`. `uv run` checks that the project's `.venv` matches `uv.lock`, fixes it if not, and then runs the command. You never need to "activate" anything, and you don't use `pip`.

### 4A.1 Install uv

#### Check it
Open a terminal and type:
```
uv --version
```
If you see something like `uv 0.x.y`, skip to 4A.2.

#### Install it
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

### 4A.2 Install Python 3.14 with uv

#### Check it
```
uv python find 3.14
```
If it prints the path to a Python 3.14 program, skip to 4A.3.

#### Install it
```
uv python install 3.14
```
uv downloads its own copy of Python 3.14. It doesn't change any other Python already on the laptop, and you don't need the python.org installer.

> **Why 3.14?** RobotPy contains compiled libraries, so each RobotPy release supports only certain Python versions. RobotPy `2026.2.2` puts Python **3.14** on the roboRIO, so we use 3.14 on our laptops too. Each robot project pins this in its `.python-version` file, and uv uses it automatically.

### 4A.3 Check that RobotPy runs
With uv, you don't install RobotPy on the laptop in general. Each robot project installs its own copy, at the exact version written in its `pyproject.toml` (the team uses `2026.2.2`; ask a mentor if that has changed).

To prove RobotPy works on this laptop, have uv run it once in a temporary environment:
```
uvx --python 3.14 --from "robotpy==2026.2.2" robotpy --help
```
The first time, this downloads a lot of packages, so it can take a few minutes. You should see a list of commands that includes `init`, `sim`, `sync`, `test` and `deploy`. You may also see a `warning:` that the `robotpy` command comes from the `robotpy-cli` package. That's normal, so ignore it.

> `uvx` runs a tool once without adding it to any project. We only use it for this check. In a robot project, always use `uv run robotpy ...`.

Later, when a robot project has a `.venv` folder, you will point VS Code at it (see [Tutorial 3](../03_FirstRobotProject/firstRobotProject.md)) so that VS Code knows about the RobotPy packages.

**Now go to [Step 5](#step-5-driver-station-software).**

***
## Step 4B. Python and RobotPy the standard way
*Skip this step if you did [Step 4A](#step-4a-python-and-robotpy-with-uv).*

### 4B.1 Install Python 3.14

#### Check it
Open a terminal. Use the command for your computer:

**Windows:**
```
py -3.14 --version
```

**macOS or Linux:**
```
python3 --version
```

For this tutorial, use Python **3.14.x**. If the command is missing or prints a different version, install the latest Python 3.14 release before continuing. On Windows and macOS, use the installer from [python.org](https://www.python.org/downloads/). On Linux, use your distribution's package manager and confirm `python3 --version` reports 3.14.

#### Install it
1. On Windows, run the installer. **On the first screen, check "Add python.exe to PATH".**
1. Close and reopen the terminal, then repeat the version check above.

> **Why does the version matter?** RobotPy contains compiled libraries, so not every RobotPy release supports every Python release. RobotPy `2026.2.2` puts Python **3.14** on the roboRIO, so we use 3.14 on our laptops too. The roboRIO's Python is installed separately when you deploy.

### 4B.2 Install RobotPy
RobotPy is the set of Python packages that lets Python control an FRC robot. Install the **exact 2026 version approved by the team**; an unpinned `pip install robotpy` may install a different version than the team's. Ask a mentor for the version in the current team project's `pyproject.toml`.

In VS Code, open a terminal with **Terminal --> New Terminal**. Upgrade pip and install the version your mentor gave you:

**Windows** (replace `2026.2.2` with the team's exact version):
```
py -3.14 -m pip install --upgrade pip
py -3.14 -m pip install "robotpy==2026.2.2"
```

**macOS** (replace `2026.2.2` with the team's exact version):
```
python3 -m pip install --upgrade pip
python3 -m pip install "robotpy==2026.2.2"
```
This downloads a lot of packages, so it can take a few minutes.

**Linux:** Prefer a virtual environment rather than installing into the operating-system Python. On Ubuntu, install Python 3.14 and its venv support (`sudo apt install python3.14 python3.14-venv`), then run:
```
python3.14 -m venv ~/robotpy-2026
source ~/robotpy-2026/bin/activate
python -m pip install --upgrade pip
python -m pip install "robotpy==2026.2.2"
```
Use `python -m robotpy ...` while the environment is active. Activate it again in each new terminal.

#### Check it
**Windows:**
```
py -3.14 -m robotpy --help
```

**macOS:**
```
python3 -m robotpy --help
```
**Linux:** with the virtual environment active:
```
python -m robotpy --help
```
You should see a list of commands that includes `init`, `sim`, `sync`, `test` and `deploy`.

> **Linux note:** If `venv` is unavailable, install the matching Python 3.14 venv package from your distribution. Do not bypass the operating system's package protection.

> **Why `py -3.14 -m robotpy` instead of just `robotpy`?** It selects the Python version explicitly and runs the RobotPy module through that Python. On macOS, use `python3 -m robotpy` after confirming `python3 --version` reports Python 3.14. On Linux, activate the venv and use `python -m robotpy`.

In VS Code, make sure the Python 3.14 interpreter you installed RobotPy into is selected: press **CTRL-SHIFT-P** (**CMD-SHIFT-P** on macOS), run **Python: Select Interpreter** and pick Python 3.14 (on Linux, the one in `~/robotpy-2026`).

***
## Step 5. Driver Station software
You do not need a Driver Station to run the simulator.

To drive the real robot in [Tutorial 8](../08_DeployToRobot/deployToRobot.md), you need the NI **FRC Driver Station**, which comes with the **2026 FRC Game Tools**. It runs only on Windows. Ask a mentor before installing it; team laptops usually already have it.

***
## Mac and Linux notes
* Skip the Microsoft Visual C++ Redistributable step.
* **uv setup:** the uv commands are the same on every operating system. Don't use `sudo` with uv. uv keeps everything in each project's `.venv`.
* **Standard setup:** use `python3` for RobotPy commands and confirm it is Python 3.14 before installing packages. On Linux, install the matching Python 3.14 `pip` and `venv` packages if they are not included with Python. Do not mix packages from different Python versions.
* The FRC Driver Station runs only on Windows. You can write, test and simulate code on macOS or Linux, but use a Windows laptop to drive the real robot.

***
## Common problems
| What you see | What to try |
|--------------|-------------|
| `uv: command not found` / `'uv' is not recognized` (uv setup) | Close **all** terminals and VS Code, then open them again. If it still fails, run the 4A.1 install again. |
| `py` or `python3` not found, or it isn't 3.14 (standard setup) | Install Python 3.14 (4B.1). On Windows, make sure "Add python.exe to PATH" was checked. |
| `DLL load failed` on Windows | Install the Visual C++ Redistributable (Step 1). |
| uv picked a different Python version | Run `uv python install 3.14`. In a robot project, check that `.python-version` says `3.14`. |
| You used `pip install robotpy` in the past and now use uv | That's OK. uv projects ignore it. Use `uv run robotpy ...` from now on. |

***
## Challenge
Show a mentor or captain a terminal that has the output of these commands.

**uv setup:**
```
uv --version
uv python find 3.14
git --version
code --version
uvx --python 3.14 --from "robotpy==2026.2.2" robotpy --help
```

**Standard setup** (on macOS/Linux use `python3` instead of `py -3.14`; on Linux, activate your venv and use `python`):
```
py -3.14 --version
git --version
code --version
py -3.14 -m robotpy --help
```

**Next:** [2. Clone and Branch](../02_CloneAndBranch/cloneAndBranch.md)
