# 2. Clone a Robot Repository and Make a Branch

All of our robot code lives on GitHub in the **Team-4536** organization. In this tutorial you will copy ("clone") a robot code repository onto your laptop, then make your own branch to work in.

## Goal

By the end you will have a team repository open in VS Code on your own published branch, and you will know how to save ("commit") your work and send it ("push") to GitHub.

## Prerequisites

* [1. Robot Laptop Setup](../01_RobotLaptopSetup/robotLaptopSetup.md)
* A GitHub account that has been added to the Team-4536 organization (ask a mentor)
* Read [using GitHub tutorial](../../using%20GitHub%20tutorial.md) for what GitHub, repositories and issues are

> If you already cloned **mb-tutorials** with the [main README](../../README.md), you already know most of this. The steps are the same for any robot repository.

***

## Vocabulary

* **Repository ("repo")**: a project folder that Git keeps a history of. For example, `mb-tutorials` or this year's robot code repo.
* **Clone**: download a copy of a repo onto your laptop.
* **Branch**: your own copy of the code inside the repo. Changes on your branch don't affect anybody else until they are merged.
* **Commit**: a saved snapshot of your changes, with a message that describes them.
* **Push / Publish**: send your commits up to GitHub, so they are safe and other people can see them.
* **Pull**: get other people's new commits from GitHub.

***

## Step 1. Clone the repository

Follow [Get your own copy](../../README.md#get-your-own-copy) in the main README (it has pictures), with one difference: copy the **HTTPS** link of the robot repository you want. Ask which one; this season's robot repo is in [github.com/Team-4536](https://github.com/Team-4536).

> **Important:** keep repos in `C:\repos`, **not** in OneDrive, Desktop or Documents. OneDrive syncing can lock files and break Git and the robot tools.

***

## Step 2. Make your own branch

Follow [Make your own branch](../../README.md#make-your-own-branch) in the main README, using a name like `yourName-practice`.

Look at the bottom left corner of VS Code. It shows which branch you are on. **Always check it before you start working.**

***

## Step 3. Save your work (commit and push)

Next we will make a small change to the code and then save that to your branch.  We call saving "commit" (select and describe your change) and "push" (sending the changes to GitHub).

1. Create a new directory under the folder UserChallenges, name it firstName_lastName.
1. Create a new file called yourName.txt in the firstName_lastName directory. Type something in it, then save it.
    > If you don't know how to create directories and files, please ask a senior member.
1. Click the **Source Control** icon. Your changed files are listed under **Changes**.
1. Hover over myFile.txt in the left nav pane, click the "+" sign to "Stage Changes" (This selects which files are included in the commit.)
1. Type a short message in the box that says what you did. For example: `Added test file`.
1. Click **Commit**. If VS Code asks "stage all your changes?", click **Yes**.
1. Click **Sync Changes** (or **Publish Branch** if you haven't published yet).

> If you don't push your commits, your work is only on that one laptop. When you switch laptops (or someone else uses yours), it is gone!

Do this every time you finish a chunk of work, and **always** before you leave for the day.

***

## Note for Future Branches: Always get the newest code (pull) first

Since we just cloned the repository, our branch is entirely up to date (or techinically "ahead" of main, because we made a small change).

However, next time you create a new **Branch** you will want update main with all the latest changes other people have made before creating the branch.

To update your branch (also called "Pull" or "Sync") click **Source Control** then click "..." then click "Pull".

***

## Challenge

1. Clone **mb-tutorials** (if you haven't already) and make a branch named `yourName-robot`.
1. Make a new file in your branch called `yourName.txt` and write one sentence about what you want to program on the robot.
1. Commit it with a good message and push it.
1. Show a mentor or captain your commit on GitHub (in the repo, click the branch dropdown, choose your branch, then click **Commits**).

**Next:** [3. Your First Robot Project](../03_FirstRobotProject/firstRobotProject.md)
