# Welcome to MinuteBots Tutorials

## Why this project exists

This is where **Team 4536, the MinuteBots**, keeps its programming instructions and tutorials. Come here to learn something new or to get a refresher. You can start with a laptop that has nothing installed and no programming experience, and work your way up to running your own code on the robot.

It is also a safe place to practice. You work on your own copy (a **branch**), so you can't break anybody else's code.

## How to use this tutorial project

### Follow the folders in order

| Step | Folder | What you will do |
| ------ | -------- | ------------------ |
| 1 | [Laptop Setup](01_LaptopSetup/laptopSetup.md) | Install Git, VS Code and Python, with or without uv |
| 2 | [How to Begin Programming](02_HowToBeginProgramming/README.md) | Learn the Python basics |
| 3 | [Programming the Robot](03_ProgrammingTheRobot/README.md) | Add RobotPy to your laptop, then write, simulate, test and deploy robot code |

Each tutorial has something to read, then a challenge or practice problems. Show your finished work to a mentor or captain. If you get stuck, ask. Everyone gets stuck on this stuff the first time.

### Get your own copy

You need Git and VS Code for this part. **If your laptop doesn't have them yet, do [Laptop Setup](01_LaptopSetup/laptopSetup.md) first** (you can read it right here on GitHub), then come back.

1. On GitHub, click the green button that says **Code** and copy the **HTTPS** link.
![The green Code button on GitHub, with the HTTPS link to copy](images/github-copy-https-clone-link.png)

1. Go to VS Code. Open a new window (**File --> New Window**) and click **Clone Git Repository...**
![Clone Git Repository on the VS Code welcome page](images/vscode-clone-git-repository.png)

1. Paste the link that you copied into the bar that pops up at the top, then press enter.
![The link pasted into the bar at the top of VS Code](images/vscode-paste-clone-url.png)

1. A window to select a folder will pop up. Double click on **Windows (C:)**. (If you don't see "C:", open "This PC" first.)
![Windows (C:) in the folder window](images/file-picker-open-c-drive.png)

1. In Windows (C:), find the folder named `repos`.
![The repos folder inside the C: drive](images/file-explorer-find-repos-folder.png)

1. If there ISN'T one, press the **New folder** button and name the new folder `repos` (no spaces, no punctuation).
![The New folder button and the new folder it makes](images/file-picker-create-new-folder.png)

1. Click once on the `repos` folder so it is highlighted, then press **Select as Repository Destination**.
![The repos folder highlighted and the Select as Repository Destination button](images/file-picker-select-repos-as-destination.png)

1. When VS Code asks if you would like to open the cloned repository, click **Open**.

### Make your own branch

1. Click the **Source Control** button in the VS Code sidebar (it looks like a tree).
![The Source Control button in the VS Code sidebar](images/vscode-open-source-control.png)

1. Now you should be in Source Control. Press the three white dots in the corner, hover your mouse over **Branch**, then select **Create Branch...**
![The three dots menu, then Branch, then Create Branch](images/vscode-create-branch-menu.png)

1. In the bar that appears at the top, type `yourName-practice` and press enter.
![Typing a new branch name](images/vscode-enter-branch-name.png)

1. Still in Source Control, click **Publish Branch**.
![The Publish Branch button in Source Control](images/vscode-publish-branch.png)

> **Important:** publish your branch, and commit and sync your changes before you stop for the day. If you don't, your work is only on that one laptop, and you could lose it when you switch computers or someone else uses yours!

### Read a tutorial in VS Code

Open a tutorial (a file ending in `.md`), then press the preview button in the top right corner to see the instructions with formatting and pictures.
![Opening HelloWorld.md, then pressing the preview button](images/vscode-open-markdown-preview.png)

**You're ready!** If you have finished [Laptop Setup](01_LaptopSetup/laptopSetup.md), start with [Hello World](02_HowToBeginProgramming/00_HelloWorld/HelloWorld.md).

## More help

* [Using GitHub](using%20GitHub%20tutorial.md): what GitHub is, and how the team uses issues
* [Git Helper](Helpers/gitHelper.md): fetch, pull, rebase, branch, merge and pull requests, as a quick reference
* [How to make a tutorial](how%20to%20make%20a%20tutorial.md): add your own tutorial, starting from the [blank tutorial](00_blankTutorial/readme.md)
* [Changelog](CHANGELOG.md): what has changed in these tutorials
