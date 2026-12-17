# Hello World MinuteBots Style

In this tutorial you will learn how to create and run your first Python program.

## Make your branch and your folder

All of your Python practice goes in your own folder, on your own branch.

1. Check that you finished [Clone and Branch](../00_CloneAndBranch/cloneAndBranch.md). Switch to `main` and pull, so you have the newest code. (If your pull request has been merged, also delete your old branch.)
1. Make a new branch named `yourName-python` and publish it, as in [Clone and Branch, Step 2](../00_CloneAndBranch/cloneAndBranch.md#step-2-make-your-own-branch).
1. In the **Explorer**, open `UserSubmissions`, then your own folder (you made it in Clone and Branch). Right-click it and choose **New Folder...**, and name the new folder `pythonBasics`.
1. In `02_HowToBeginProgramming/00_HelloWorld`, right-click `MyHelloWorld.py` and choose **Copy**. Then right-click your `pythonBasics` folder and choose **Paste**. You will edit your copy, so the original stays the same for the next person.

## Open a Terminal

1. Open a new Terminal Window using Terminal --> New Terminal

NOTE: the short cut next to it! **CTRL-SHIFT-`**

This terminal is where you will enter all the commands to run Python programs (including the Robot Code itself!)

## Which command runs Python on your laptop?

Use **uv**, which you installed in [Laptop Setup](../../01_LaptopSetup/laptopSetup.md). The other Python basics tutorials use these same commands.

| What it does | Command |
| ------------ | ------- |
| Checks the Python version | `uv run --python 3.14 python --version` |
| Runs a program | `uv run --python 3.14 MyHelloWorld.py` |

## Check that Python is installed correctly

Type the "Checks the Python version" command into the new terminal. You should see something like this:

```text
Python 3.14.7
```

(The last number may be different, that's ok!)

If you see an error such as `not recognized` or `command not found`, check [Common problems](../../01_LaptopSetup/laptopSetup.md#common-problems) or ask an experienced programming team member.

## Run your first Python program

1. Move into your `pythonBasics` folder. If your terminal is in the `mb-tutorials` folder, type (replace `yourName` with your folder's name):

   ```bash
   cd UserSubmissions/yourName/pythonBasics
   ```

2. Type the "Runs a program" command.

   ```bash
   uv run --python 3.14 MyHelloWorld.py
   ```

   You should see:

   ```text
   Hello, New Programmer! Welcome to the MinuteBots!
   ```

## Activity A. Modify HelloWorld

1. Open your copy of MyHelloWorld.py, review the file and see if you have some ideas about how it might work.

1. Replace "New Programmer" with your name.
1. Add some addtional text that is your own. Try adding an additional line.
1. A comment is a line in code that python ignores. Comments are therefore only for human convenience. You can make a comment by putting this symbol # in front of the line you want to comment.

Commit and sync your changes ([Clone and Branch, Step 4](../00_CloneAndBranch/cloneAndBranch.md#step-4-save-your-work-commit-and-push)). Then demonstrate the results to a mentor, captain or the team.
