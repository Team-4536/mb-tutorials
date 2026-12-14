# Project Issues to Resolve

Outstanding work on the tutorials as of 2026-12-13 (v0.1.6), ready to copy into the GitHub issues log. When an item is logged, add its issue number here.

## New items

| # | Suggested issue title | What's wrong | Where |
|---|-----------------------|--------------|-------|
| 1 | Fix "commit to main" in How to make a tutorial | It tells students to commit straight to `main`, against the branch steps everywhere else | [how to make a tutorial.md](how%20to%20make%20a%20tutorial.md) |
| 2 | Fix the For Loops song example | It fails with `IndentationError` if copied, because it mixes tabs and spaces | [forLoops.md](02_HowToBeginProgramming/3.%20For%20Loops/forLoops.md) |
| 3 | Fix For Loops prerequisites | It requires Functions, which are taught later | [forLoops.md](02_HowToBeginProgramming/3.%20For%20Loops/forLoops.md) |
| 4 | Finish Import Statements | "How do I use them?" and the practice problems are empty | [importStatements.md](02_HowToBeginProgramming/6.%20Import%20Statements/importStatements.md) |
| 5 | Finish PhotonVision (may already be covered by #23 or #33) | It stops mid-sentence at "Once you" | [photonVision.md](03_ProgrammingTheRobot/PhotonVision/photonVision.md) |
| 6 | Finish Updating Laptops | The macOS section just says "TODO: fix" | [updatingLaptops.md](01_LaptopSetup/UpdatingLaptops/updatingLaptops.md) |
| 7 | Fix the sample project `robot.py` | Every line is commented out, so there is no robot to run | [UserChallenges/donn/robot.py](03_ProgrammingTheRobot/UserChallenges/donn/robot.py) |
| 8 | Match practice branch names | The five `practice.py` files in folders 1 to 5 say `yourName-practice-2026`; the README says `yourName-practice` | [02_HowToBeginProgramming](02_HowToBeginProgramming/README.md) |
| 9 | Update or remove the 2025 `RobotCode` example | It uses RobotPy 2025, and Tutorial 4 still has students read it | [RobotCode](RobotCode), [Tutorial 4](03_ProgrammingTheRobot/04_RobotLifecycle/robotLifecycle.md) |
| 10 | Test the tutorials on a Windows laptop and a robot | Check both setups (uv and standard), VS Code debugging and deploying. So far only the main uv commands have been run, on Linux | All tutorials |
| 11 | Move the tutorials to RobotPy 2027 | Do this after the 2026 season | [Programming the Robot](03_ProgrammingTheRobot/README.md) |

## Issues already open

| Issue | Status |
|-------|--------|
| #23 finish photonvision tutorial, #33 photonvision | Both cover PhotonVision. Use one of them for item 5 |
| #29 Teach Use of the Python Debugger in VSCode | A [tutorial](02_HowToBeginProgramming/7.%20Debugger/debugger.md) exists. Check it against the issue, then close |
| #25 how to create tutorials | A [tutorial](how%20to%20make%20a%20tutorial.md) exists. Check it against the issue (and item 1), then close |
| #28 Write Tutorials for Making FRC Tests | [Tutorial 6](03_ProgrammingTheRobot/06_TestingRobotCode/testingRobotCode.md) covers the teaching part. The issue also asks for tests on FRC-2026 |
| #26 how to log in and out of github | Not covered by any tutorial |
