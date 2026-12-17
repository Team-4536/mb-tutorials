# 4. Running the 2026 Simulator

You can't always have the robot, and even when you do, testing brand new code on it is risky. The **simulator** runs your robot code on your laptop and pretends to be the robot and the Driver Station.

## Goal

By the end you will be able to start the simulator, change the robot's mode, drive with a keyboard or Xbox controller, and watch values on the dashboard.

## Prerequisites

* [3. The Robot Lifecycle](../03_RobotLifecycle/robotLifecycle.md)
* You are still on your `yourName-robot` branch (check the bottom left of VS Code) and in your `UserSubmissions/yourName/robot/` folder. You keep this one branch from Tutorial 2 through Tutorial 6.
* An Xbox controller is nice to have, but you can use the keyboard instead

***

## Step 1. Code that uses a controller

In your `UserSubmissions/yourName/robot/` folder, replace `robot.py` with:

```python
import ntcore
import wpilib
import wpimath

class MyRobot(wpilib.TimedRobot):
    def __init__(self) -> None:
        super().__init__()
        self.controller = wpilib.XboxController(0)
        self.motor = wpilib.PWMSparkMax(0)
        table = ntcore.NetworkTableInstance.getDefault().getTable("Tutorial")
        self.speed_publisher = table.getDoubleTopic("Motor Speed").publish()

    def robotPeriodic(self) -> None:
        speed = self.motor.get()
        self.speed_publisher.set(speed)

    def teleopPeriodic(self) -> None:
        speed = -self.controller.getLeftY()
        speed = wpimath.applyDeadband(speed, 0.05)
        self.motor.set(speed)

    def disabledInit(self) -> None:
        self.motor.stopMotor()
```

* `XboxController(0)` reads the controller plugged into **port 0** of the Driver Station.
* `PWMSparkMax(0)` is a motor controller plugged into **PWM port 0** on the roboRIO. (A simulated PWM motor is the easiest way to see the value change.)
* `motor.set()` takes a number from **-1.0** (full backward) to **1.0** (full forward). `motor.stopMotor()` sets it to 0.
* **Why the minus sign?** On a controller, pushing the stick **up** gives a **negative** Y value. We flip it so up = forward.
* `wpimath.applyDeadband(speed, 0.05)` treats anything between -0.05 and 0.05 as **0**. Real sticks rarely rest at exactly 0, so without a deadband the motor would creep.
* `robotPeriodic` runs in **every** mode, so the dashboard shows the motor's real value (`motor.get()`) even while disabled.
* The publisher writes the number to the `Tutorial/Motor Speed` NetworkTables topic. RobotPy 2026 uses `ntcore` for this direct NetworkTables example.

## Step 2. Start the simulator

In the terminal, inside the folder with `robot.py`:

```bash
uv run robotpy sim
```

The **Robot Simulation** window opens. Here are the parts you'll use most:

| Window | What it's for |
| -------- | --------------- |
| **Robot State** | Choose **Disconnected**, **Disabled**, **Autonomous**, **Teleoperated** or **Test**. This is like the Driver Station's enable button. |
| **System Joysticks** | Every controller the laptop can see, plus fake "Keyboard 0-3" controllers |
| **Joysticks** | Ports 0-5, like the Driver Station's USB tab. Your code reads from these. |
| **PWM Outputs** | Shows the value being sent to each PWM motor |
| **NetworkTables** | Shows values published by robot code, including the `Tutorial/Motor Speed` topic |

> Can't find a window? Look in the menus at the top of the simulator window (for example **NetworkTables**, or **Hardware** for PWM Outputs). Drag windows by their title bars to arrange them. The simulator saves its layout and joystick setup in `simgui.json`, `simgui-window.json` and `simgui-ds.json` next to your `robot.py`. These files are just your own window setup, so you don't need to commit changes to them.

## Step 3. Connect a controller

**Keyboard:** drag **Keyboard 0** from **System Joysticks** onto **Joystick[0]** in the **Joysticks** window. To see which keys move which axis, open **DS --> Keyboard 0 Settings**. (Usually **W/S** is axis 1, which is the left stick Y.)

Keyboard 0 starts with only part of an Xbox controller. To set up **all** of it (both sticks, triggers, all buttons and the D-pad), follow [Using your keyboard as an Xbox controller](keyboardController.md). Do this before the Challenge below if you don't have a controller.

**Xbox controller:** plug it in with USB. It appears in **System Joysticks**. Drag it onto **Joystick[0]**. Check **Map gamepad** so the buttons and axes match a real Xbox controller.

## Step 4. Drive

1. In **Robot State**, click **Teleoperated**.
1. Push the left stick up and down (or press W/S).
1. Watch **PWM[0]** in **PWM Outputs** and `/Tutorial/Motor Speed` in **NetworkTables** change.
1. Click **Disabled** and push the stick again. `disabledInit` calls `stopMotor()`, which sets the motor to 0, and WPILib also blocks motor output while the robot is disabled.

## Step 5. Stop the simulator

Close the simulator window, or click in the terminal and press **CTRL-C**.

**Every time you change your code, stop the simulator and start it again.** It does not reload your code automatically.

***

## Common problems

| What you see | What it means |
| -------------- | --------------- |
| `Warning: Joystick Axis 1 missing (max 0), check if all controllers are plugged in` | Nothing is in **Joystick[0]**. Drag a keyboard or controller there. |
| `Loop time of 0.02s overrun` | Something in a periodic method is too slow. Did someone use `sleep()`? (See Tutorial 3.) |
| `ModuleNotFoundError` for a RobotPy or vendor package | Your laptop is missing a package. While on the internet, run `uv sync`. If that doesn't fix it, the package isn't in the `[project]` dependencies yet: add it with `uv add "<package>==<version>"` (see [Tutorial 2](../02_FirstRobotProject/firstRobotProject.md)). |
| `could not find robot.py` or similar | Your terminal is in the wrong folder. `cd` into the folder with `robot.py`. |
| The robot crashes and prints a big red **traceback** | Read it from the **bottom up**. The last line says what went wrong, and the lines above it say which file and line number. |
| The simulator GUI crashes while starting on Linux | Check the desktop/GTK setup. `uv run robotpy sim --nogui` can confirm that robot code starts, but it does not provide the simulator windows or controller mapping. |

***

## Challenge

1. Use the **right** stick's Y axis (`getRightY()`; **I/K** on the [keyboard setup](keyboardController.md)) to control a second motor on port 1. Stop both motors in `disabledInit`.
1. When the **A** button is held (`self.controller.getAButton()`; Xbox A when **Map gamepad** is enabled, or **Z** on the keyboard), scale both motors' commands to **half** speed.
1. Publish a Boolean topic named `A Button` in the `Tutorial` NetworkTables table and set it to the button's current state.
1. Show a mentor or captain all three working in the simulator.
1. Commit and sync your work ([Clone and Branch, Step 4](../../02_HowToBeginProgramming/00_CloneAndBranch/cloneAndBranch.md#step-4-save-your-work-commit-and-push)).

**Next:** [5. Testing Robot Code](../05_TestingRobotCode/testingRobotCode.md)
