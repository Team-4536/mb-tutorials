# Git Helper: Fetch, Pull, Rebase, Branch, Merge and Pull Requests

A quick reference for the Git things you will do over and over. Come back to it any time you forget a command. It is a **helper**, not a lesson: other tutorials will link here when they need one of these steps.

## Goal

By the end you will be able to get other people's changes, keep your branch up to date, make a branch, merge, and open a pull request to get your work into the team's code.

## Prerequisites

* Git and VS Code installed ([Laptop Setup](../01_LaptopSetup/laptopSetup.md))
* A repo cloned on your laptop and your own branch published ([Clone the repository](../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md#step-1-clone-the-repository) and [Make your own branch](../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md#step-2-make-your-own-branch))
* Read [using GitHub tutorial](../using%20GitHub%20tutorial.md) for what GitHub and repositories are

> **Where to type the commands:** open the VS Code terminal with **Terminal --> New Terminal**. It opens inside your repo folder. Most of these also have a button in the **Source Control** sidebar, shown in each section.

***

## Vocabulary

* **Local**: the copy on your laptop.
* **Remote** (`origin`): the copy on GitHub.
* **Fetch**: look at what is new on GitHub **without** changing your files.
* **Pull**: fetch **and** bring the new commits into your branch.
* **Rebase**: replay your commits on top of the newest code, so your history stays in a straight line.
* **Merge**: combine two branches into one.
* **Pull request (PR)**: a request on GitHub to merge your branch into another branch, so teammates can review it first.

***

## 1. Fetch: see what's new

```bash
git fetch
```

Fetch downloads new commits from GitHub but **doesn't touch your files**, so it is always safe. Use it when you want to look before you change anything.

To see what you would get:

```bash
git status
```

It says things like `Your branch is behind 'origin/yourName-practice' by 2 commits`.

**In VS Code:** the circular arrows at the bottom left do a fetch and a pull together. For only a fetch, press the three dots in Source Control, then **Pull, Push**, then **Fetch**.

***

## 2. Pull: get the newest code

```bash
git pull
```

Pull is a fetch, then it brings the new commits into the branch you are on. Do this **every time you sit down to work**, and again before you push.

> **Commit first.** If you have unsaved changes to the same files that changed on GitHub, Git will stop and ask you to commit or stash first (see [Stash](#extra-stash-put-your-changes-aside)).

**In VS Code:** **Sync Changes** in Source Control, or the circular arrows at the bottom left.

***

## 3. Pull with rebase: keep a straight history

When you and a teammate both added commits to the same branch, a plain `git pull` adds an extra "Merge branch..." commit. To avoid it, replay your commits on top of theirs:

```bash
git pull --rebase
```

You can make this the default for every repo on your laptop:

```bash
git config --global pull.rebase true
```

### Rebase your branch onto the newest main

Want to practice this with a partner? See [Clone and Branch 2: Update Your Branch with Rebase](../02_HowToBeginProgramming/00_CloneAndBranch/rebaseYourBranch.md).

To bring the team's latest `main` into your branch:

```bash
git fetch
git rebase origin/main
```

> **Warning:** rebase rewrites your commits. Only rebase a branch that **only you** use. If you already pushed it, Git will refuse a normal push afterward. Use this safer version, and never use plain `--force`:
>
> ```bash
> git push --force-with-lease
> ```
>
> If you are not sure, use **merge** (section 5). It is slower to read but can't hurt anyone.

### If the rebase stops with a conflict

Git stops when two people changed the same lines. See [Fix a merge conflict](#extra-fix-a-merge-conflict), then:

```bash
git add <the file you fixed>
git rebase --continue
```

To give up and go back to how things were:

```bash
git rebase --abort
```

***

## 4. Create a branch

A branch is your own copy of the code. Make one for every new job.

1. Switch to the branch you want to start from, and update it:

    ```bash
    git switch main
    git pull
    ```

1. Create your new branch and switch to it:

    ```bash
    git switch -c yourName-what-you-are-doing
    ```

1. Publish it to GitHub the first time you push:

    ```bash
    git push -u origin yourName-what-you-are-doing
    ```

Useful branch commands:

| Command | What it does |
| --------- | -------------- |
| `git branch` | List your local branches. The `*` marks the one you are on. |
| `git switch otherBranch` | Move to another branch. |
| `git branch -d oldBranch` | Delete a branch on your laptop (only if it is already merged). |
| `git push origin --delete oldBranch` | Delete a branch on GitHub. |

**In VS Code:** Source Control, three dots, **Branch**, **Create Branch...** (with pictures in [Clone and Branch](../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md#step-2-make-your-own-branch)). The branch you are on is always shown at the bottom left.

> Name branches so a teammate can tell what they are for, for example `yourName-add-intake-timer`.

***

## 5. Merge

Merging combines the work from one branch into another.

### Bring the newest main into your branch

Do this while **you are on your branch**:

```bash
git fetch
git merge origin/main
```

If nothing conflicts, Git makes a "merge commit" and you are done. Then `git push`.

### Merge your branch into main

On our team you **don't** merge into `main` from your laptop. You open a **pull request** (next section), and the merge happens on GitHub after someone reviews it.

**In VS Code:** three dots in Source Control, **Branch**, **Merge Branch...**, then pick the branch to bring in.

***

## 6. Create a pull request

A pull request asks the team to review your branch and merge it into theirs.

1. Commit and push all your work. Check that `git status` says `nothing to commit`.
1. Update your branch with the newest code (section 5, "Bring the newest main into your branch"), and push again.
1. On GitHub, open the repo. A yellow bar says **yourName-practice had recent pushes**. Click **Compare & pull request**. (If you don't see the bar, click **Pull requests**, then **New pull request**.)
1. Check the two branches at the top: **base** is where your work is going (usually `main`), and **compare** is your branch.
1. Write a short **title** that says what changed, and a **description** of what you did and how you tested it. Mention the issue it finishes, for example `Closes #12`.
1. Click **Create pull request**.
1. Ask a mentor or captain to review it. Answer each comment, or fix it and push again. The PR updates by itself.
1. Once it is approved, a mentor or captain merges it (**Merge pull request**, then **Delete branch**) and tells you. You don't merge your own pull request.

**After they tell you it is merged, clean up your laptop:**

```bash
git switch main
git pull
git branch -d yourName-what-you-are-doing
```

> Starting every new job from a fresh, updated `main` means you never carry old work along by accident.

You can also do all of this from the terminal with the GitHub CLI: `gh pr create`. It is optional.

***

## Suggested extras

Things you will need soon after the six above.

### Extra: the everyday loop

```bash
git status                 # what changed?
git add .                  # stage everything
git commit -m "Added teleop timer"
git pull --rebase          # get anything new first
git push
```

**In VS Code:** type a message and click **Commit**, then **Sync Changes**. See [Clone a Robot Repository and Make a Branch](../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md).

### Extra: fix a merge conflict

A conflict means two people changed the same lines. Git marks both versions in the file:

```text
<<<<<<< HEAD
speed = 0.5
=======
speed = 0.8
>>>>>>> origin/main
```

1. Open the file. VS Code shows **Accept Current Change**, **Accept Incoming Change** and **Accept Both Changes** above each conflict. Pick one (or edit by hand), and make sure no `<<<<<<<`, `=======` or `>>>>>>>` lines are left.
1. Stage and finish:

    ```bash
    git add <the file you fixed>
    git commit
    ```

    (During a rebase, use `git rebase --continue` instead of `git commit`.)

If you can't tell which version is right, **ask the person who wrote the other change**.

### Extra: stash (put your changes aside)

Need to switch branches or pull but aren't ready to commit?

```bash
git stash          # hide your changes
git pull
git stash pop      # bring them back
```

### Extra: undo things

| I want to... | Command |
| -------------- | --------- |
| Throw away my edits to one file (not committed yet) | `git restore fileName` |
| Unstage a file I added by mistake | `git restore --staged fileName` |
| Undo my last commit but keep the changes (not pushed yet) | `git reset --soft HEAD~1` |
| Undo a commit that is already pushed | `git revert <commit id>` (makes a new commit that cancels it) |

> `git restore fileName` **permanently deletes** your edits to that file. Make sure you mean it.

### Extra: look around

```bash
git log --oneline -10      # the last 10 commits
git diff                   # what I changed but haven't committed
git diff main              # how my branch differs from main
```

***

## Practice

Use your own practice branch, so nothing here can hurt anyone.

1. Run `git fetch`, then `git status`. Does it say you are behind GitHub?
1. Create a branch named `yourName-git-practice` from an updated `main`. Publish it.
1. Make a file called `yourName-git.txt` with one sentence in it. Commit and push it.
1. Ask a mentor to add a commit to `main` (or make one on GitHub in a different file). Then run `git fetch` and `git rebase origin/main`. Check `git log --oneline` to see your commit sitting on top.
1. Make a **conflict** on purpose: change the same line of a file on two branches, then merge one into the other. Fix it using [Fix a merge conflict](#extra-fix-a-merge-conflict).
1. Open a pull request for your branch. Show it to a mentor. Once they have merged it, delete the branch on your laptop.

## Quick reference

| Task | Command |
| ------ | --------- |
| See what's new, change nothing | `git fetch` |
| Get new commits | `git pull` |
| Get new commits, straight history | `git pull --rebase` |
| Replay my branch on newest main | `git rebase origin/main` |
| New branch | `git switch -c name` |
| Publish a branch | `git push -u origin name` |
| Bring main into my branch | `git merge origin/main` |
| Open a pull request | GitHub: **Compare & pull request** |
| Delete a merged branch | `git branch -d name` |
