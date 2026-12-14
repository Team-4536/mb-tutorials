# Hello World MinuteBots Style
In this tutorial you will learn how to create and run your first Python program.

## Open a Terminal 
1. Open a new Terminal Window using Terminal --> New Terminal 

NOTE: the short cut next to it! **CTRL-SHIFT-`**

This terminal is where you will enter all the commands to run Python programs (including the Robot Code itself!)


## Which command runs Python on your laptop?
This tutorial shows the Windows standard setup. Use the commands for the setup you chose in [Laptop Setup](../../01_LaptopSetup/laptopSetup.md):

| Setup | Check the version | Run the program |
|-------|-------------------|-----------------|
| Standard, Windows | `py --version` | `py MyHelloWorld.py` |
| Standard, macOS/Linux | `python3 --version` | `python3 MyHelloWorld.py` |
| uv (any computer) | `uv run --python 3.14 python --version` | `uv run --python 3.14 MyHelloWorld.py` |

## Check that Python is installed correctly.
1. Type "py --version" into the new terminal. 

It should look something like this:
```
$ py --version
Python 3.14.7
```
(Your version number may be higher, that's probably ok!):

If it shows something like this:
```
py : The term 'py' is not recognized...
```
Please talk to a experienced programming team member.

## Run your first Python program.
1. Move into the folder that has the program in it. If your terminal is in the `mb-tutorials` folder, type:
```
cd 02_HowToBeginProgramming/00_HelloWorld
```
1. Type "py MyHelloWorld.py" into your terminal.  It should look something like this:
```
$ py MyHelloWorld.py 
Hello, New Programmer! Welcome to the MinuteBots!
```

## Activity A. Modify HelloWorld
1. Open MyHelloWorld.py, review the file and see if you have some ideas about how it might work.

1. Replace "New Programmer" with your name.
1. Add some addtional text that is your own. Try adding an additional line.
1. A comment is a line in code that python ignores. Comments are therefore only for human convenience. You can make a comment by putting this symbol # in front of the line you want to comment.

Demonstrate the results to a mentor, captain or the team.
