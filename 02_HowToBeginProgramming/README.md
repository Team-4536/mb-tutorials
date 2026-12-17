# How to Begin Programming

These tutorials get you started with this project and teach you the Python basics. You don't need any programming experience.

## Before you start

* Finish [Laptop Setup](../01_LaptopSetup/laptopSetup.md), so that Git, VS Code and Python work on your laptop.

## Where your work goes

The first tutorial, [Clone and Branch](00_CloneAndBranch/cloneAndBranch.md), shows you how to get your own copy of this project and make your own folder in `UserSubmissions`. From then on, **all of your practice goes in `UserSubmissions/yourName/pythonBasics/`**. Each tutorial tells you which file to copy there. Leave the original files in the tutorial folders alone.

To run a file in your folder, open a terminal (**Terminal --> New Terminal**) and type (replace `yourName` with your folder's name, and `1practice.py` with the file you want to run):

```bash
cd UserSubmissions/yourName/pythonBasics
uv run --python 3.14 1practice.py
```

You don't need RobotPy for any of these. To run a file, use the uv command from [Hello World](00_HelloWorld/HelloWorld.md#which-command-runs-python-on-your-laptop).

## Do these in order

| # | Tutorial | What it covers |
| --- | ---------- | ---------------- |
| Start | [Clone and Branch](00_CloneAndBranch/cloneAndBranch.md) | Get your own copy and branch, make your folder, save your work and open a pull request |
| Advanced (optional) | [Clone and Branch 2: Rebase](00_CloneAndBranch/rebaseYourBranch.md) | With a partner, update your branch after someone else's work is merged, and keep the history clean |
| 0 | [Hello World](00_HelloWorld/HelloWorld.md) | Run and change your first Python program |
| 1 | [Make A Variable](1.%20Make%20A%20Variable/makeAVariable.md) | Store numbers, text and true/false values |
| 2 | [If Statements](2.%20If%20Statements/ifStatements.md) | Run code only when something is true |
| 3 | [For Loops](3.%20For%20Loops/forLoops.md) | Repeat code |
| 4 | [Calling A Function](4.%20Calling%20A%20Function/CallAFunction.md) | Use functions that already exist |
| 5 | [Defining A Function](5.%20Defining%20A%20Function/defineAFunction.md) | Write your own functions |
| 6 | [Import Statements](6.%20Import%20Statements/importStatements.md) | Use libraries (this one isn't finished yet) |
| 7 | [Debugger](7.%20Debugger/debugger.md) | Pause your code and find out why it doesn't work |

When you finish, make sure your work is committed and synced, and open a pull request into `main` ([Clone and Branch, Step 6](00_CloneAndBranch/cloneAndBranch.md#step-6-open-a-pull-request)). A mentor or captain merges it.

**Next:** [Programming the Robot](../03_ProgrammingTheRobot/README.md)
