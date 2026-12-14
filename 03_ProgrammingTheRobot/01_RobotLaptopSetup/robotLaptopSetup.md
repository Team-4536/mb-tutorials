# 1. Robot Laptop Setup (2026)
In this tutorial you will add the robot tools to a laptop that already runs Python, so that you can write, test and simulate MinuteBots robot code with RobotPy 2026.

## Goal
By the end you will have RobotPy working on your laptop, using the same setup (**uv** or **standard**) you chose in [Laptop Setup](../../01_LaptopSetup/laptopSetup.md).

## Prerequisites
* [Laptop Setup](../../01_LaptopSetup/laptopSetup.md): Git, VS Code with the Python extension, and Python 3.14 (with uv or the standard way)
* An internet connection (the MinuteBots wifi is fine, but **not** the robot's wifi, because the robot has no internet)
* Ask a mentor first if the laptop needs an administrator password to install programs

> **Team laptops:** many of these steps may already be done. Do the **"Check it"** step first where there is one. If it works, skip to the next section.

***
## How the two setups run robot code
Keep using the setup you already chose.

| | **uv setup** | **Standard setup** |
|---|---|---|
| Installs RobotPy with | `uv add` / `uv sync`, into each project's own `.venv` folder | `pip install`, into the laptop's Python 3.14 |
| Runs robot commands with | `uv run robotpy sim` | `py -3.14 -m robotpy sim` (Windows) or `python3 -m robotpy sim` (macOS/Linux) |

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

Do Step 1 whichever setup you use. Then do **Step 2A** (uv) **or** **Step 2B** (standard), not both.

> **Why does the Python version matter?** RobotPy contains compiled libraries, so each RobotPy release supports only certain Python versions. RobotPy `2026.2.2` puts Python **3.14** on the roboRIO, so we use 3.14 on our laptops too. The roboRIO's Python is installed separately when you deploy.

***
## Step 1. Install the Microsoft Visual C++ Redistributable (Windows only)
RobotPy uses some code written in C++, and Windows needs this package to run it. If it is missing, you will get confusing `DLL load failed` errors later.

1. Download **vc_redist.x64.exe** from [Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe).
1. Run it. If it says it is already installed, that's fine. Click close.

On macOS and Linux, skip this step.

***
## Step 2A. RobotPy with uv
*Skip to [Step 2B](#step-2b-robotpy-the-standard-way) if you use the standard setup.*

### How uv works in a robot project
uv gives **every robot project its own private copy** of Python packages, called a **virtual environment** (a `.venv` folder next to `robot.py`). The exact versions are written down in the project's files, so every laptop on the team runs the same versions:

| File | What it is | Commit it to Git? |
|------|------------|-------------------|
| `pyproject.toml` | The project's "shopping list": Python version and packages | **Yes** |
| `uv.lock` | The exact version of every package uv installed. uv writes it for you | **Yes** |
| `.python-version` | Which Python version this project uses (`3.14`) | **Yes** |
| `.venv/` | The installed packages. uv rebuilds it any time | **No** |

You will make these files in [Tutorial 3](../03_FirstRobotProject/firstRobotProject.md).

Every robot command starts with `uv run`, for example `uv run robotpy sim`. `uv run` checks that the project's `.venv` matches `uv.lock`, fixes it if not, and then runs the command. You never need to "activate" anything, and you don't use `pip`.

### Check that RobotPy runs
With uv, you don't install RobotPy on the laptop in general. Each robot project installs its own copy, at the exact version written in its `pyproject.toml` (the team uses `2026.2.2`; ask a mentor if that has changed).

To prove RobotPy works on this laptop, have uv run it once in a temporary environment:
```
uvx --python 3.14 --from "robotpy==2026.2.2" robotpy --help
```
The first time, this downloads a lot of packages, so it can take a few minutes. You should see a list of commands that includes `init`, `sim`, `sync`, `test` and `deploy`. You may also see a `warning:` that the `robotpy` command comes from the `robotpy-cli` package. That's normal, so ignore it.

> `uvx` runs a tool once without adding it to any project. We only use it for this check. In a robot project, always use `uv run robotpy ...`.

Later, when a robot project has a `.venv` folder, you will point VS Code at it (see [Tutorial 3](../03_FirstRobotProject/firstRobotProject.md)) so that VS Code knows about the RobotPy packages.

**Now go to [Step 3](#step-3-driver-station-software).**

***
## Step 2B. RobotPy the standard way
*Skip this step if you did [Step 2A](#step-2a-robotpy-with-uv).*

RobotPy is the set of Python packages that lets Python control an FRC robot. Install the **exact 2026 version approved by the team**; an unpinned `pip install robotpy` may install a different version than the team's. Ask a mentor for the version in the current team project's `pyproject.toml`.

### Install it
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

**Linux:** Prefer a virtual environment rather than installing into the operating-system Python. On Ubuntu, make sure Python 3.14 has its venv support (`sudo apt install python3.14 python3.14-venv`), then run:
```
python3.14 -m venv ~/robotpy-2026
source ~/robotpy-2026/bin/activate
python -m pip install --upgrade pip
python -m pip install "robotpy==2026.2.2"
```
Use `python -m robotpy ...` while the environment is active. Activate it again in each new terminal.

### Check it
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
## Step 3. Driver Station software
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
| `uv`, `py` or `python3` not found, or Python isn't 3.14 | Go back to [Laptop Setup](../../01_LaptopSetup/laptopSetup.md#common-problems). |
| `DLL load failed` on Windows | Install the Visual C++ Redistributable (Step 1). |
| uv picked a different Python version | Run `uv python install 3.14`. In a robot project, check that `.python-version` says `3.14`. |
| You used `pip install robotpy` in the past and now use uv | That's OK. uv projects ignore it. Use `uv run robotpy ...` from now on. |

***
## Challenge
Show a mentor or captain a terminal that has the output of the command for your setup.

**uv setup:**
```
uvx --python 3.14 --from "robotpy==2026.2.2" robotpy --help
```

**Standard setup** (on macOS use `python3` instead of `py -3.14`; on Linux, activate your venv and use `python`):
```
py -3.14 -m robotpy --help
```

**Next:** [2. Clone and Branch](../02_CloneAndBranch/cloneAndBranch.md)
