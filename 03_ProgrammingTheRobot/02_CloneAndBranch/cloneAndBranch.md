# 2. Clone and Branch: Your Practice Space

All of our code lives on GitHub in the **Team-4536** organization. In this tutorial you will copy ("clone") the **mb-tutorials** repository onto your laptop, make your own branch, and learn the save-and-share loop you will use every time you work.

## Goal

By the end you will have **mb-tutorials** open in VS Code on your own published branch, with your own named folder in `UserChallenges`. You will have committed a file there, pushed it to GitHub, and opened a pull request so a mentor can review it and merge it into `main` for you.

## Prerequisites

* [1. Robot Laptop Setup](../01_RobotLaptopSetup/robotLaptopSetup.md)
* A GitHub account that has been added to the Team-4536 organization (ask a mentor)
* Read [using GitHub tutorial](../../using%20GitHub%20tutorial.md) for what GitHub, repositories and issues are

> **Need the commands instead of the buttons?** Everything here is also in the [Git Helper](../../Helpers/gitHelper.md). Keep it handy. This tutorial links to the part you need at each step.

***

## Vocabulary

* **Repository ("repo")**: a project folder that Git keeps a history of. For example, `mb-tutorials`.
* **Clone**: download a copy of a repo onto your laptop.
* **Branch**: your own copy of the code inside the repo. Changes on your branch don't affect anybody else until they are merged.
* **Commit**: a saved snapshot of your changes, with a message that describes them.
* **Push / Publish**: send your commits up to GitHub, so they are safe and other people can see them.
* **Pull**: get other people's new commits from GitHub.
* **`main`**: the team's official branch. Everyone's finished work ends up here.
* **Pull request (PR)**: a request on GitHub to merge your branch into `main`, so a mentor can review it first.

***

## Where you work: your `UserChallenges` folder

Every tutorial from here on has you write code. **All of your work goes in one place:**

```text
03_ProgrammingTheRobot/UserChallenges/yourName/
```

Nothing else in the repo is yours to change. Keeping to your own folder means you can't break anyone else's work, and a mentor knows where to look.

***

## Step 1. Clone the repository

Follow [Get your own copy](../../README.md#get-your-own-copy) in the main README. It has pictures. Clone **mb-tutorials**.

> **Important:** keep repos in `C:\repos`, **not** in OneDrive, Desktop or Documents. OneDrive syncing can lock files and break Git and the robot tools.

> **First time?** VS Code may open a browser window and ask you to sign in to GitHub. Sign in with the account a mentor added to Team-4536, then come back to VS Code.

***

## Step 2. Make your own branch

Look at the bottom left corner of VS Code. It should say `main`. Your new branch is a copy of the branch you are on, so make sure it is `main` first. (If it says something else, click it and choose `main`.)

Follow [Make your own branch](../../README.md#make-your-own-branch) in the main README, and name it `yourName-practice`. That section ends with **Publish Branch**, so when you finish, your branch is already on GitHub.

Look at the bottom left again. It should now show `yourName-practice`. **Always check it before you start working.**

> Want to do this from the terminal? See [Create a branch](../../Helpers/gitHelper.md#4-create-a-branch) in the Git Helper.

***

## Step 3. Make your folder and a file

1. Click the **Explorer** icon (top icon on the left).
1. Open `03_ProgrammingTheRobot`, then right-click the `UserChallenges` folder and choose **New Folder...**. If `UserChallenges` isn't there, make it inside `03_ProgrammingTheRobot` first.
1. Name the new folder after yourself, with no spaces (for example `donn`).
1. Right-click your new folder and choose **New File...**. Name it `hello.txt`.
1. Type one sentence in it about what you want to program on the robot, and save with **Ctrl+S**.

***

## Step 4. Save your work (commit and push)

Do this every time you finish a chunk of work, and **always** before you leave for the day.

1. Click the **Source Control** icon. Your new file is listed under **Changes**.
1. Type a short message in the box that says what you did. For example: `Added my hello file`.
1. Click **Commit**. If VS Code asks "stage all your changes?", click **Yes**.
1. Click **Sync Changes**.

Check that it worked: on GitHub, open the repo, click the branch dropdown, choose `yourName-practice`, and find your folder. Then click **Commits** to see your message at the top.

> If you don't push your commits, your work is only on that one laptop. When you switch laptops (or someone else uses yours), it is gone!

***

## Step 5. Every time you sit down: pull, work, save

This is the loop you will repeat for every tutorial:

1. **Pull.** Click **Sync Changes** in Source Control (or the circular arrows next to the branch name at the bottom left). This gets new commits from GitHub for your branch.
1. **Check the branch** at the bottom left says `yourName-practice`.
1. **Work** in your `UserChallenges/yourName` folder.
1. **Commit and sync**, as in Step 4.

> **If something goes wrong:** VS Code or Git may say you have changes in the way, or a conflict. Don't panic and don't delete anything. See [Pull](../../Helpers/gitHelper.md#2-pull-get-the-newest-code), [Fix a merge conflict](../../Helpers/gitHelper.md#extra-fix-a-merge-conflict) and [Undo things](../../Helpers/gitHelper.md#extra-undo-things) in the Git Helper, or ask a mentor.

***

## Step 6. Open a pull request

A pull request asks a mentor to review your branch and merge it into `main`. The mentor does the merging, not you. This is how all work gets into the team's code.

1. Make sure everything is committed and synced (Step 4). In Source Control, **Changes** should be empty.
1. Bring in anything new from `main`. In the terminal (**Terminal --> New Terminal**), run:

    ```bash
    git fetch
    git merge origin/main
    ```

    If Git reports a conflict, see [Fix a merge conflict](../../Helpers/gitHelper.md#extra-fix-a-merge-conflict). Then click **Sync Changes**.
1. On GitHub, open the repo. A yellow bar says **yourName-practice had recent pushes**. Click **Compare & pull request**. (If you don't see it, click **Pull requests**, then **New pull request**.)
1. Check the two branches at the top: **base** should be `main`, and **compare** should be `yourName-practice`.
1. Write a short **title** (for example `Add donn's hello file`) and a one or two sentence **description** of what you did.
1. Click **Create pull request**.
1. Ask a mentor or captain to review it. If they leave comments, fix the files, commit, and sync. The pull request updates by itself.
1. When it is approved, a mentor or captain merges it into `main` and tells you. **You don't merge your own pull request.** They also delete your branch on GitHub.

**After they tell you it is merged, clean up your laptop** so your next job starts from fresh code:

```bash
git switch main
git pull
git branch -d yourName-practice
```

For your next tutorial, make a new branch from the updated `main` (Step 2). For every command here, see [Create a pull request](../../Helpers/gitHelper.md#6-create-a-pull-request) in the Git Helper.

***

## Challenge

1. Clone **mb-tutorials** (if you haven't already) and make your `yourName-practice` branch from `main`.
1. Make your named folder in `UserChallenges`, with `hello.txt` inside it.
1. Commit it with a good message and push it.
1. Open a pull request into `main`.
1. Show a mentor or captain your pull request. Once a mentor or captain tells you it is merged, clean up your branch.

**Next:** [3. Your First Robot Project](../03_FirstRobotProject/firstRobotProject.md)
