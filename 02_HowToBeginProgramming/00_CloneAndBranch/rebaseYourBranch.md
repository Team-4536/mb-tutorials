# Clone and Branch 2 (Advanced): Update Your Branch with Rebase

Two people make branches from the same `main`. One of them gets their work merged first. Now `main` has moved on, and the other person's branch is out of date. In this tutorial you will practice that exact situation with a partner, then bring your branch up to date so that its history stays in one clean, straight line.

## Goal

By the end you will be able to:

* Tell when your branch is behind `main`
* Move your branch on top of the newest `main` with **rebase**
* Push the rebased branch safely with `--force-with-lease`
* Keep committing afterward without making a mess of the history

## Prerequisites

* [Clone and Branch](cloneAndBranch.md), including the pull request step
* A partner (a teammate who is also doing this tutorial), and a mentor or captain who can merge pull requests. No partner? See [Working alone](#working-alone).
* Read [Pull with rebase](../../Helpers/gitHelper.md#3-pull-with-rebase-keep-a-straight-history) in the Git Helper

> **Terminal only:** the steps below use the VS Code terminal (**Terminal --> New Terminal**), because the Source Control buttons can't do a rebase. After a rebase, **don't click Sync Changes**. Use the commands in Step 7.

***

## Vocabulary

* **Rebase**: take your commits off your branch and replay them, one at a time, on top of the newest code. Your commits get new IDs, as if you had started your branch from the newest `main`.
* **Merge**: combine two branches. If both have new commits, Git makes an extra "merge commit".
* **Force push**: replace a branch on GitHub with your local version, even if the history is different. After a rebase you must do this once.
* **`--force-with-lease`**: a safer force push. Git refuses if somebody else added commits to the branch that you haven't seen.

***

## The problem

You and your partner both start from the same `main` (call its latest commit **B**). Each of you adds one commit on your own branch:

```text
main:            A --- B
                        \--- C   (you: yourName-rebase)
                        \--- D   (your partner: partnerName-rebase)
```

Your partner's pull request is approved and merged into `main` first:

```text
main:            A --- B ------ M     (M is the merge of D)
                        \      /
                         \--- D
                        \--- C   (your branch is still based on B)
```

Your branch doesn't have M. If you merge `main` into your branch, Git adds another merge commit. If you **rebase**, your commit is replayed on top of M:

```text
main:            A --- B ------ M
                                 \--- C'   (your commit, replayed)
```

`C'` is the same change as `C`, now sitting on the newest code. The history is one straight line, and your pull request only shows your own work.

***

## Step 1. Start from the same `main` (both partners)

Do this at the same time. In the terminal:

```bash
git switch main
git pull
```

Check that you are both on the same latest commit with `git log --oneline -1`. The first few characters (the commit ID) should match.

## Step 2. Make your branch and your file (both partners)

Use your own name in place of `yourName` (for example `alex-rebase`). The VS Code terminal opens in the top folder of the repo, which is where these commands expect to run:

```bash
git switch -c yourName-rebase
mkdir -p UserSubmissions/yourName
echo "yourName was here" > UserSubmissions/yourName/rebase.txt
git add .
git commit -m "Add yourName's rebase file"
git push -u origin yourName-rebase
```

> **Wait here** until your partner has also pushed their branch. Both branches must start from the same `main`, **before** anything is merged.

## Step 3. Your partner's work gets merged first

1. **Partner only:** open a pull request for `partnerName-rebase` into `main` (see [Create a pull request](../../Helpers/gitHelper.md#6-create-a-pull-request)).
1. A mentor or captain reviews it, merges it, and tells you.
1. **You:** don't open your pull request yet, and don't merge anything yourself. `main` has now moved on without you.

## Step 4. See that you are behind

In your terminal, on your branch:

```bash
git fetch --prune
git log --oneline --graph --all
```

The graph shows your commit and your partner's commit going off in two directions from the same point, with your partner's merge commit on `main`. To list the commits on `main` that you don't have yet:

```bash
git log --oneline HEAD..origin/main
```

You should see your partner's commit and the "Merge pull request" commit. This is the list your rebase will put underneath your work.

> `git status` alone won't tell you this. It only compares your branch with your own copy on GitHub.

## Step 5. Rebase onto the newest `main`

Make sure you are on your own branch (`git branch` shows a `*` next to it), then:

```bash
git rebase origin/main
```

You should see something like:

```text
Successfully rebased and updated refs/heads/yourName-rebase.
```

Look at the history again:

```bash
git log --oneline --graph
```

Your commit now sits at the very top, directly on top of your partner's merge. There is no fork at the bottom of your work any more.

## Step 6. Notice what Git says now

```bash
git status
```

It says your branch and `origin/yourName-rebase` have **diverged** (something like "ahead 3, behind 1"). That's expected. Your commit was replayed, so it has a **new ID**, and GitHub still has the old one.

Try a normal push:

```bash
git push
```

Git refuses with `Updates were rejected`. That's correct. Git doesn't know that the "different" commit is just your old one.

## Step 7. Push with `--force-with-lease`

Your branch is the only copy of that work, so replacing GitHub's version is safe:

```bash
git push --force-with-lease
```

You should see `(forced update)`. Check:

```bash
git status
```

It should say your branch is up to date with `origin/yourName-rebase`.

> **Rules for rebasing:**
>
> * Only rebase a branch that **only you** work on.
> * Use `--force-with-lease`. **Never** use plain `--force`.
> * Don't click **Sync Changes** in VS Code right after a rebase. It tries to pull and merge, which brings the old commit back.

## Step 8. Keep working, with a clean history

Make a second change and push it normally:

```bash
echo "a second line" >> UserSubmissions/yourName/rebase.txt
git add .
git commit -m "Add a second line"
git push
```

No force is needed this time, because GitHub already has your rebased history. Check it:

```bash
git log --oneline --graph
```

Your two commits sit in a straight line on top of your partner's merge.

## Step 9. Open your pull request

Open a pull request for `yourName-rebase` into `main`, like you did in [Clone and Branch, Step 6](cloneAndBranch.md#step-6-open-a-pull-request). On the pull request's **Commits** tab you should see only your **two** commits, and GitHub should say it can merge with no conflicts. A mentor or captain merges it and tells you.

Then clean up, like before:

```bash
git switch main
git pull
git branch -d yourName-rebase
```

***

## If the rebase stops with a conflict

You won't hit this in the steps above, because you and your partner changed different files. It happens when you both changed the same lines. Git stops in the middle of the rebase and lists the file.

1. Open the file and fix it ([Fix a merge conflict](../../Helpers/gitHelper.md#extra-fix-a-merge-conflict)). Make sure no `<<<<<<<`, `=======` or `>>>>>>>` lines are left.
1. Stage it and continue:

   ```bash
   git add <the file you fixed>
   git rebase --continue
   ```

1. Not sure what to do? Go back to how things were before the rebase:

   ```bash
   git rebase --abort
   ```

Then ask a mentor.

## Working alone

You can play both people. Make two branches from the same `main`, `yourName-rebase-a` and `yourName-rebase-b`, each with its own file, and push both. Open a pull request for **b** and ask a mentor to merge it. Then do Steps 4 to 9 on **a**.

## Make it a habit

* Before you open a pull request, and any time you hear that `main` has changed, run `git fetch` and `git rebase origin/main`.
* If you only want the newest commits of your own branch, `git pull --rebase` does a fetch and a rebase together. See the [Git Helper](../../Helpers/gitHelper.md#3-pull-with-rebase-keep-a-straight-history).

***

## Challenge

1. With your partner, do the whole scenario: two branches from the same `main`, your partner's merged first, then Steps 4 to 9 for you.
1. Show a mentor or captain the output of `git log --oneline --graph` for your branch, with a straight line and no "Merge branch" commit.
1. Swap roles: this time **you** get merged first, and your partner rebases.

**Back to:** [Clone and Branch](cloneAndBranch.md)
