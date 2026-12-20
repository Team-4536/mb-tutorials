# 5. Testing 2027 Robot Code

A **test** is code that checks your other code automatically. RobotPy can start your robot, run it through autonomous and teleop super fast (no waiting for real time) and tell you if it crashed. **`robotpy deploy` runs the tests before it puts code on the robot, and it won't deploy if a test fails.** That's why you need to know this before Tutorial 7.

## Goal

By the end you will be able to run the built-in robot tests, read the results, and write a simple test of your own.

## Prerequisites

* [4. Running the Simulator](../04_Simulator/simulator.md)
* You are still on your `yourName-robot` branch (check the bottom left of VS Code) and in your `UserCode/yourName/robot/` folder. You keep this one branch from Tutorial 2 through Tutorial 6.

***

## Step 1. Add the built-in tests

In your `UserCode/yourName/robot/` folder:

```bash
uv run robotpy add-tests
```

For RobotPy 2027, this creates `tests/robot_test.py`. It imports the basic tests that come with **wpilib**:

```python
from wpilib.testing.robot_tests import *
```

These tests exercise common robot modes and check that the robot code starts and runs without crashing. The exact test names and number may vary with the pinned RobotPy release.

## Step 2. Run the tests

```bash
uv run robotpy test
```

When everything works, the end of the output has a pytest summary with no failures. For example:

```text
tests/robot_test.py .s..                                                 [100%]

========================= 4 passed, 1 skipped in 2.89s =========================
```

Each `.` is a test that passed. The `s` is a skipped test: it checks **OpModes**, a new 2027 feature our robot doesn't use. A failed test shows an **F**, along with a report about what went wrong. Like any traceback, read it from the bottom up.

> For the tested RobotPy `2027.0.0a8` release, the built-in tests are `test_autonomous`, `test_disabled`, `test_operator_control` and `test_practice` (4 passes), plus `test_opmode` (skipped). Your mentor-pinned release may report a different count.

## Step 3. Break it on purpose

1. In `teleop_periodic`, add a line that will crash, like `print(10 / 0)`.
1. Run `uv run robotpy test` again. Which tests fail? Find `ZeroDivisionError` and the line number in the output.
1. Remove the bad line and make sure all runnable tests pass again.

***

## Step 4. Write your own test

Built-in tests only check that the robot doesn't **crash**. Your own tests can check that it does the **right thing**.

Create a new file: `tests/teleop_test.py`. (Test files must end in `_test.py` or start with `test_`, and test functions must start with `test_`.)

This test goes with the controller robot from [Tutorial 4](../04_Simulator/simulator.md) (the `robot.py` you have now). It pushes a pretend stick all the way up and checks that the motor follows:

```python
from wpilib.simulation import XboxControllerSim


def test_stick_drives_motor(control, robot):
    stick = XboxControllerSim(0)
    with control.run_robot():
        stick.set_left_y(-1.0)
        stick.notify_new_data()
        control.step_timing(seconds=1, autonomous=False, enabled=True)
        assert robot.motor.get_throttle() > 0.9
```

What it does:

* `control` and `robot` are given to you by RobotPy. `robot` is **your** `MyRobot` object, so you can look at anything you stored in `self`.
* `control.run_robot()` starts the robot code.
* `XboxControllerSim(0)` is a pretend controller on port 0. `set_left_y(-1.0)` pushes its left stick all the way up.
* `control.step_timing(...)` runs the robot for 1 second of **pretend** time in teleop, enabled. (It takes way less than 1 real second.)
* `assert` means "this had better be true, or the test fails".

Run `uv run robotpy test` and confirm the new test passes.

***

## Challenge

Do this in the same `tests/teleop_test.py` file, with the same controller robot.

1. Make sure `uv run robotpy test` passes for it.
1. Write a test that checks the motor command is **zero** after the robot is disabled. Use `motor.get_throttle()` to read the motor command. The test runs teleop first, sets the motor to a nonzero value, then disables the robot:

   ```python
   def test_motor_stops_when_disabled(control, robot):
       with control.run_robot():
           control.step_timing(seconds=1, autonomous=False, enabled=True)
           robot.motor.set_throttle(0.5)
           control.step_timing(seconds=1, autonomous=False, enabled=False)
           assert robot.motor.get_throttle() == 0
   ```

   This passes because the Tutorial 4 robot calls `stop_motor()` in `disabled_init`. WPILib blocks hardware output while disabled, but a motor controller's getter can still report its last commanded setpoint unless your code clears it.

1. Commit and sync your work ([Clone and Branch, Step 4](../../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md#step-4-save-your-work-commit-and-push)).

**Next:** [6. Debugging Robot Code](../06_DebuggingRobotCode/debuggingRobotCode.md)
