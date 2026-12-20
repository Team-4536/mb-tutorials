# Laptop Setup

In this tutorial you will install the tools you need to write and run Python programs. You will add the robot tools later, in [Robot Laptop Setup](../03_ProgrammingTheRobot/01_RobotLaptopSetup/robotLaptopSetup.md).

## Goal

By the end you will have Git, VS Code and Python 3.15 working on your laptop, with Python installed by **uv**.

## Prerequisites

* A computer running Windows, macOS or Linux. Update it first (Windows users: see [Updating Laptops](UpdatingLaptops/updatingLaptops.md)).
* An internet connection (the MinuteBots wifi is fine, but **not** the robot's wifi, because the robot has no internet)
* Ask a mentor first if the laptop needs an administrator password to install programs

> **Team laptops:** many of these steps may already be done. Do the **"Check it"** step in each section first. If it works, skip to the next section.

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

## Step 3. Python with uv

**[uv](https://docs.astral.sh/uv/)** is a tool that installs Python and keeps track of the packages each project uses.

### 3.1 Install uv

#### Check it

Open a terminal and type:

```bash
uv --version
```

If you see something like `uv 0.x.y`, skip to 3.2.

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

### 3.2 Install Python 3.15 with uv

#### Check it

```bash
uv python find 3.15
```

If it prints the path to a Python 3.15 program, you're done. Go to the [Challenge](#challenge).

#### Install it

```bash
uv python install 3.15
```

uv downloads its own copy of Python 3.15. It doesn't change any other Python already on the laptop, and you don't need the python.org installer.

***

## Why Python 3.15?

The robot tools (RobotPy) only work with certain Python versions, and the robot itself runs Python 3.15 (with the RobotPy 2027 version these tutorials use). Using the same version from the start means you won't have to change it later.

***

## Common problems

| What you see | What to try |
| -------------- | ------------- |
| `uv: command not found` / `'uv' is not recognized` | Close **all** terminals and VS Code, then open them again. If it still fails, run the 3.1 install again. |
| `git` or `code` not found right after you installed it | Close **all** terminals, then open a new one. |

***

## Challenge

Show a mentor or captain a terminal that has the output of these commands.

```bash
git --version
code --version
uv --version
uv python find 3.15
```

**Next:** [Clone and Branch](../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md), to get your own copy of this project and your own branch. Then start [How to Begin Programming](../02_HowToBeginProgramming/README.md).
