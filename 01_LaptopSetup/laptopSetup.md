# Laptop Setup

In this tutorial you will install the tools you need to write and run Python programs. You will add the robot tools later, in [Robot Laptop Setup](../03_ProgrammingTheRobot/01_RobotLaptopSetup/robotLaptopSetup.md).

## Goal

By the end you will have Git, VS Code and Python 3.14 working on your laptop, set up one of two ways: **with uv** or **the standard way**.

## Prerequisites

* A computer running Windows, macOS or Linux. Update it first (Windows users: see [Updating Laptops](UpdatingLaptops/updatingLaptops.md)).
* An internet connection (the MinuteBots wifi is fine, but **not** the robot's wifi, because the robot has no internet)
* Ask a mentor first if the laptop needs an administrator password to install programs

> **Team laptops:** many of these steps may already be done. Do the **"Check it"** step in each section first. If it works, skip to the next section.

***

## Choose your setup: uv or standard

There are two ways to install Python. Both run the same code. **Pick one and use it for every tutorial**, including the robot ones. Ask a mentor if you aren't sure which one your laptop uses.

| | **uv setup** | **Standard setup** |
| --- | --- | --- |
| Installs Python with | `uv python install 3.14` | The installer from python.org (or Linux packages) |
| Runs a Python file with | `uv run --python 3.14 myFile.py` | `py myFile.py` (Windows) or `python3 myFile.py` (macOS/Linux) |
| Good for | Keeping every laptop on exactly the same versions | Laptops that already have Python installed |

Do Steps 1 and 2 whichever setup you pick. Then do **Step 3A** (uv) **or** **Step 3B** (standard), not both.

***

## Step 1. Install Git

Git keeps a history of your code and sends it to GitHub.

### Check it

Open a terminal (on Windows, open **PowerShell** from the Start menu) and type:

```bash
git --version
```

If you see something like `git version 2.x`, skip to Step 2.

### Install it

* **Windows:** download Git for Windows from [git-scm.com](https://git-scm.com/download/win), run the installer and accept the defaults.
* **macOS:** install Git from [git-scm.com](https://git-scm.com/download/mac) or install Apple's Command Line Tools.
* **Linux:** install Git using your distribution's package manager.

Open a **new** terminal and run `git --version` again.

***

## Step 2. Install VS Code and the Python extension

VS Code is the program we write code in.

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

## Step 3A. Python with uv

*Skip to [Step 3B](#step-3b-python-the-standard-way) if you picked the standard setup.*

**[uv](https://docs.astral.sh/uv/)** is a tool that installs Python and keeps track of the packages each project uses.

### 3A.1 Install uv

#### Check it

Open a terminal and type:

```bash
uv --version
```

If you see something like `uv 0.x.y`, skip to 3A.2.

#### Install it

**Windows** (in PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS or Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Close the terminal, open a **new** one and run `uv --version` again. If the command is still not found, ask a mentor to check that uv's folder is on your `PATH`.

> **Already have uv?** Run `uv self update` once at the start of the season to get the latest version.

### 3A.2 Install Python 3.14 with uv

#### Check it

```bash
uv python find 3.14
```

If it prints the path to a Python 3.14 program, you're done. Go to the [Challenge](#challenge).

#### Install it

```bash
uv python install 3.14
```

uv downloads its own copy of Python 3.14. It doesn't change any other Python already on the laptop, and you don't need the python.org installer.

**Now skip to the [Challenge](#challenge).**

***

## Step 3B. Python the standard way

*Skip this step if you did [Step 3A](#step-3a-python-with-uv).*

### Check it

Open a terminal. Use the command for your computer:

**Windows:**

```powershell
py -3.14 --version
```

**macOS or Linux:**

```bash
python3 --version
```

For these tutorials, use Python **3.14.x**. If the command is missing or prints a different version, install the latest Python 3.14 release.

### Install it

* **Windows:** download the installer from [python.org](https://www.python.org/downloads/) and run it. **On the first screen, check "Add python.exe to PATH".**
* **macOS:** download the installer from [python.org](https://www.python.org/downloads/) and run it.
* **Linux:** use your distribution's package manager. On Ubuntu: `sudo apt install python3.14 python3.14-venv`. If `python3` is still a different version afterward, type `python3.14` instead of `python3`.

Close and reopen the terminal, then repeat the version check above.

***

## Why Python 3.14?

The robot tools (RobotPy) only work with certain Python versions, and the robot itself runs Python 3.14. Using the same version from the start means you won't have to change it later.

***

## Common problems

| What you see | What to try |
| -------------- | ------------- |
| `uv: command not found` / `'uv' is not recognized` (uv setup) | Close **all** terminals and VS Code, then open them again. If it still fails, run the 3A.1 install again. |
| `py` or `python3` not found, or it isn't 3.14 (standard setup) | Install Python 3.14 (Step 3B). On Windows, make sure "Add python.exe to PATH" was checked. |
| `git` or `code` not found right after you installed it | Close **all** terminals, then open a new one. |

***

## Challenge

Show a mentor or captain a terminal that has the output of these commands.

**uv setup:**

```bash
git --version
code --version
uv --version
uv python find 3.14
```

**Standard setup** (on macOS/Linux use `python3` instead of `py -3.14`):

```bash
git --version
code --version
py -3.14 --version
```

**Next:** if you don't have your own copy of this project yet, [get one](../README.md#get-your-own-copy). Then start [How to Begin Programming](../02_HowToBeginProgramming/README.md).
