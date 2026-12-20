# Project Issues to Resolve

Outstanding work on the tutorials as of 2026-12-13 (v0.1.7), ready to copy into the GitHub issues log. When an item is logged, add its issue number here.

## New items

| # | Suggested issue title | What's wrong | Where |
| --- | ----------------------- | -------------- | ------- |
| 1 | Fix "commit to main" in How to make a tutorial | It tells students to commit straight to `main`, against the branch steps everywhere else | [how to make a tutorial.md](how%20to%20make%20a%20tutorial.md) |
| 2 | Fix the For Loops song example | It fails with `IndentationError` if copied, because it mixes tabs and spaces | [forLoops.md](02_HowToBeginProgramming/3.%20For%20Loops/forLoops.md) |
| 3 | Fix For Loops prerequisites | It requires Functions, which are taught later | [forLoops.md](02_HowToBeginProgramming/3.%20For%20Loops/forLoops.md) |
| 4 | Finish Import Statements | "How do I use them?" and the practice problems are empty | [importStatements.md](02_HowToBeginProgramming/6.%20Import%20Statements/importStatements.md) |
| 5 | Finish PhotonVision (may already be covered by #23 or #33) | It stops mid-sentence at "Once you" | [photonVision.md](03_ProgrammingTheRobot/PhotonVision/photonVision.md) |
| 6 | Finish Updating Laptops | The macOS section just says "TODO: fix" | [updatingLaptops.md](01_LaptopSetup/UpdatingLaptops/updatingLaptops.md) |
| 7 | Fix the sample project `robot.py` | Every line is commented out, so there is no robot to run | [UserCode/donn/robot/robot.py](UserCode/donn/robot/robot.py) |
| 8 | Match practice branch names | **Fixed in v0.1.12:** the `practice.py` files now say to copy them into `UserCode/yourName/pythonBasics/` instead of naming a branch | [02_HowToBeginProgramming](02_HowToBeginProgramming/README.md) |
| 9 | Update or remove the 2025 `RobotCode` example | It uses RobotPy 2025, and Tutorial 3 still has students read it | [RobotCode](RobotCode), [Tutorial 3](03_ProgrammingTheRobot/03_RobotLifecycle/robotLifecycle.md) |
| 10 | Test the tutorials on a Windows laptop and a robot | Check the uv setup, VS Code debugging and deploying. So far only the main uv commands have been run, on Linux | All tutorials |
| 11 | Update the tutorials for the final RobotPy 2027 release | **Moved to the `2027.0.0a8` pre-release in v0.1.15.** See [the checklist](#when-the-final-2027-release-comes-out) | [Programming the Robot](03_ProgrammingTheRobot/README.md) |

## When the final 2027 release comes out

The tutorials use the pre-release RobotPy `2027.0.0a8`. When the final release is out:

- [ ] Change `2027.0.0a8` to the final version in Programming the Robot (README, Tutorials 1, 2 and 5, keyboard page) and in `UserCode/donn/robot/pyproject.toml`, then run `uv lock` there
- [ ] Check which Python version the final release puts on the robot (`2027.0.0a8` uses 3.15) and change the tutorials if it differs
- [ ] Run every code example and test again. Check names that are still changing, especially motor and controller methods
- [ ] In the simulator, check the menus and the [keyboard page](03_ProgrammingTheRobot/04_Simulator/keyboardController.md) (axis and button numbers, **Map gamepad**, **Utility**)
- [ ] With a SystemCore: check USB port, connecting, first deploy, and `--nc`
- [ ] With the final FIRST Driver Station: check the steps in [Tutorial 7](03_ProgrammingTheRobot/07_DeployToRobot/deployToRobot.md)
- [ ] Remove the pre-release warnings

## Subsystem tutorials (new)

**Goal:** a student who finishes these can make a small, working change to our team's robot code. Tutorials 1 to 8 stop at a single `robot.py`, but our robot code is split into **subsystems** (one file for each part of the robot). These items fill that gap with small practice subsystems based on last year's robot.

Do items 12 to 14 first, in order. After that, different people can take items 15 to 20 at the same time, as long as the items listed under "Needs" are done.

| # | Suggested issue title | Main new idea | Needs |
| --- | ----------------------- | --------------- | ------- |
| 12 | Choose the subsystem pattern the tutorials will teach | Match our real robot code | - |
| 13 | Create a subsystem starter project | Project layout | 12 |
| 14 | Write the first subsystem tutorial: intake | What a subsystem is; one motor | 13 |
| 15 | Write the indexer subsystem tutorial | Reading a sensor | 14 |
| 16 | Write the drive subsystem tutorial | Several motors working together | 14 |
| 17 | Write the shooter subsystem tutorial | Holding a speed | 14 |
| 18 | Write the turret subsystem tutorial | Moving to an angle, with limits | 14 |
| 19 | Write the climber subsystem tutorial | Safety limits | 14 |
| 20 | Write the vision subsystem tutorial | Using camera data | 14, and 5 for real cameras |
| 21 | Write the "subsystems working together" tutorial | Coordinating subsystems | 15, 17 |
| 22 | Write the "work on OUR robot" tutorial | Changing the real robot code | 14 |

### Every subsystem tutorial (items 14 to 20) is done when

Copy this checklist into each of those issues.

- [ ] The example is small, and runs in the simulator without a robot
- [ ] The motors stop when the robot is disabled
- [ ] It sends at least one useful value to NetworkTables, so students can see what it is doing
- [ ] It has at least one automatic test (see [Tutorial 5](03_ProgrammingTheRobot/05_TestingRobotCode/testingRobotCode.md))
- [ ] The page has a goal, prerequisites, an explanation and a challenge where the student adds something to the example
- [ ] It is listed in the [Programming the Robot README](03_ProgrammingTheRobot/README.md)
- [ ] Someone who didn't write it has followed it from start to finish

### Details for each issue

#### 12. Choose the subsystem pattern the tutorials will teach

- Look at how the team's current robot code organizes its subsystems, and compare it with the 2025 example in [RobotCode](RobotCode).
- With a mentor, decide which pattern to teach. Write down the methods every subsystem must have and how controller input reaches it.
- List the motor controllers, sensors and libraries the real robot uses, so the examples can match where possible.
- Use the answer to settle item 9 (update or remove the 2025 example).
- **Done when:** the decision is written in the issue and a mentor has agreed to it.

#### 13. Create a subsystem starter project

- Make a RobotPy 2027 project that uses the pattern from item 12. It should have the shared structure but no robot parts yet.
- Decide where the project goes, and how students copy it into their `UserCode` folder.
- **Done when:** a student can copy it, start the simulator and pass the built-in tests, with the uv setup.

#### 14. Write the first subsystem tutorial: intake

- Explain what a subsystem is, why we use them, and when each of its methods runs.
- Example: one motor. Hold one button to pull a ball in and another to push it out. Let go and it stops.
- Challenge idea: change the speed, or make one button turn the intake on and off.

#### 15. Write the indexer subsystem tutorial

- Example: one motor that moves a ball along, and a sensor that stops it when a ball is in place.
- Show how to fake the sensor in the simulator.
- Challenge idea: count the balls.

#### 16. Write the drive subsystem tutorial

- Example: a simple drive with left and right sides, driven with the controller.
- Finish with a short explanation of how our real robot's drive is different.
- Challenge idea: add a slow mode button.

#### 17. Write the shooter subsystem tutorial

- Example: a wheel that spins up to a chosen speed, holds it, and reports when it is ready to shoot.
- Explain why setting motor power is not the same as controlling speed.
- Challenge idea: add a second speed for longer shots.

#### 18. Write the turret subsystem tutorial

- Example: turn to a chosen angle and stop there, without going past a limit on either side.
- Explain why the limits matter (a real turret can twist its wires or hit something).
- Challenge idea: add a button that returns the turret to the center.

#### 19. Write the climber subsystem tutorial

- Example: a hook that goes up and down, and stops by itself at the top and bottom.
- Explain how to prevent climbing by accident, for example by needing two buttons.
- Challenge idea: show on NetworkTables whether the hook is up, down or moving.

#### 20. Write the vision subsystem tutorial

- Example: read whether a target is visible and how far left or right it is, using made-up values so no camera is needed.
- Cover what the robot should do when it can't see a target.
- Link to the PhotonVision tutorial (item 5) for setting up real cameras.
- Challenge idea: if the turret (item 18) is done, point it at the target.

#### 21. Write the "subsystems working together" tutorial

- Example: use the intake, indexer and shooter together. Collect a ball, hold it, and feed it only when the shooter is ready.
- Explain where this code belongs, so that subsystems don't control each other's motors.
- Challenge idea: add the turret or vision.
- **Done when:** the whole sequence runs in the simulator and has a test showing that a ball is not fed before the shooter is ready.

#### 22. Write the "work on OUR robot" tutorial

- Give a short tour of the team's robot code, matching each real subsystem to its practice version.
- Walk through one very small change: make a branch, change it, simulate it, test it, open a pull request, then try it on the robot with a mentor.
- Collect a few beginner-sized tasks in the robot code's issues for students to pick from.
- Update the end of [Tutorial 7](03_ProgrammingTheRobot/07_DeployToRobot/deployToRobot.md), which currently says "You're done", to point to the subsystem tutorials.
- **Done when:** a student who has finished the earlier tutorials has made a small change to the team's robot code and had it reviewed.

## Issues already open

| Issue | Status |
| ------- | -------- |
| #23 finish photonvision tutorial, #33 photonvision | Both cover PhotonVision. Use one of them for item 5 |
| #29 Teach Use of the Python Debugger in VSCode | A [tutorial](02_HowToBeginProgramming/7.%20Debugger/debugger.md) exists. Check it against the issue, then close |
| #25 how to create tutorials | A [tutorial](how%20to%20make%20a%20tutorial.md) exists. Check it against the issue (and item 1), then close |
| #28 Write Tutorials for Making FRC Tests | [Tutorial 5](03_ProgrammingTheRobot/05_TestingRobotCode/testingRobotCode.md) covers the teaching part. The issue also asks for tests on FRC-2026 |
| #26 how to log in and out of github | Not covered by any tutorial |
