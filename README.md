# Welcome to MinuteBots Tutorials

## Why this project exists

This is where **Team 4536, the MinuteBots**, keeps its programming instructions and tutorials. Come here to learn something new or to get a refresher. You can start with a laptop that has nothing installed and no programming experience, and work your way up to running your own code on the robot.

It is also a safe place to practice. You work on your own copy (a **branch**) and in your own folder, so you can't break anybody else's code.

## What you will learn

By the end you will be able to:

* Set up a laptop with Git, VS Code, Python and the robot tools
* Use Git and GitHub: clone a repository, make a branch, commit, push, and open a pull request
* Write Python: variables, `if` statements, loops, functions, imports and the debugger
* Write robot code with RobotPy: create a robot project, understand the robot lifecycle, run it in the simulator, test it, debug it, and deploy it to the robot

## What is in this repository

### The tutorials, in order

Follow these in order. Each tutorial has something to read, then a challenge or practice problems. Show your finished work to a mentor or captain. If you get stuck, ask. Everyone gets stuck on this stuff the first time.

| Step | Where | What you will do |
| ------ | ------- | ------------------ |
| 1 | [Laptop Setup](01_LaptopSetup/laptopSetup.md) | Install Git, VS Code and Python with uv. [Updating Laptops](01_LaptopSetup/UpdatingLaptops/updatingLaptops.md) covers keeping them current |
| 2 | [How to Begin Programming](02_HowToBeginProgramming/README.md) | Start with [Clone and Branch](02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md): get your own copy of this repository, make your own branch and folder, save your work, and open a pull request. Then learn the Python basics. There is also an advanced, optional [rebase tutorial](02_HowToBeginProgramming/00_CloneAndBranch/rebaseYourBranch.md) for updating your branch after a teammate's work is merged |
| 3 | [Programming the Robot](03_ProgrammingTheRobot/README.md) | Add RobotPy to your laptop, then write, simulate, test, debug and deploy robot code |

### Everything else

* [UserSubmissions](UserSubmissions): **your** folder. Make a folder here named after yourself, with `pythonBasics` inside it for the Python tutorials and `robot` for the robot project. It is the only part of the repository you change.
* [Using GitHub](using%20GitHub%20tutorial.md): what GitHub is, and how the team uses issues
* [Git Helper](Helpers/gitHelper.md): fetch, pull, rebase, branch, merge and pull requests, as a quick reference
* [RobotCode](RobotCode): an example robot project that the tutorials read
* [How to make a tutorial](how%20to%20make%20a%20tutorial.md): add your own tutorial, starting from the [blank tutorial](00_blankTutorial/readme.md)
* [Project Issues to Resolve](Project%20Issues%20to%20Resolve.md): known problems and planned tutorials
* [Changelog](CHANGELOG.md): what has changed in these tutorials

## How the team works with this repository

1. Everyone has their own **branch** (for example `yourName-practice`) that starts as a copy of `main`, the team's official branch.
1. You work only in your own folder in `UserSubmissions`, and **commit** and **push** often.
1. When you finish a tutorial, you open a **pull request**. A mentor or captain reviews it, merges it into `main`, and tells you.
1. For the next tutorial you start again with a fresh branch from the updated `main`.

[Clone and Branch](02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md) teaches every one of these steps, with pictures.

## Ready to start?

If your laptop doesn't have Git, VS Code and Python yet, start with [Laptop Setup](01_LaptopSetup/laptopSetup.md). Then do [Clone and Branch](02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md), the first tutorial in How to Begin Programming, and after that start with [Hello World](02_HowToBeginProgramming/00_HelloWorld/HelloWorld.md).
