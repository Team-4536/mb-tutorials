# Hello World MinuteBots Style

In this tutorial you will learn how to create and run your first Python program.

## Open a Terminal

1. Open a new Terminal Window using Terminal --> New Terminal

NOTE: the short cut next to it! **CTRL-SHIFT-`**

This terminal is where you will enter all the commands to run Python programs (including the Robot Code itself!)

## Which command runs Python on your laptop?

Use the setup you chose in [Laptop Setup](../../01_LaptopSetup/laptopSetup.md). The other Python basics tutorials use these same commands.

| Setup | Check the version | Run a program |
| ------- | ------------------- | --------------- |
| **uv** | `uv run --python 3.14 python --version` | `uv run --python 3.14 MyHelloWorld.py` |
| Standard, Windows | `py -3.14 --version` | `py -3.14 MyHelloWorld.py` |
| Standard, macOS/Linux | `python3 --version` | `python3 MyHelloWorld.py` |

## Check that Python is installed correctly

Type the "Check the version" command for your setup into the new terminal. You should see something like this:

```text
Python 3.14.7
```

(The last number may be different, that's ok!)

If you see an error such as `not recognized` or `command not found`, check [Common problems](../../01_LaptopSetup/laptopSetup.md#common-problems) or ask an experienced programming team member.

## Run your first Python program

1. Move into the folder that has the program in it. If your terminal is in the `mb-tutorials` folder, type:

   ```bash
   cd 02_HowToBeginProgramming/00_HelloWorld
   ```

2. Type the "Run a program" command for your setup.

   **uv:**

   ```bash
   uv run --python 3.14 MyHelloWorld.py
   ```

   **Standard** (on macOS/Linux use `python3` instead of `py -3.14`):

   ```powershell
   py -3.14 MyHelloWorld.py
   ```

   You should see:

   ```text
   Hello, New Programmer! Welcome to the MinuteBots!
   ```

## Activity A. Modify HelloWorld

1. Open MyHelloWorld.py, review the file and see if you have some ideas about how it might work.

1. Replace "New Programmer" with your name.
1. Add some addtional text that is your own. Try adding an additional line.
1. A comment is a line in code that python ignores. Comments are therefore only for human convenience. You can make a comment by putting this symbol # in front of the line you want to comment.

Demonstrate the results to a mentor, captain or the team.
