# 2026 → 2027 Name Cheat Sheet

RobotPy 2027 renames almost everything to **snake_case** (lowercase words joined with `_`). This page lists the names our tutorials use, with their 2027 names. The 2027 names were checked against the RobotPy `2027.0.0a8` package files (an alpha), so check them again when the final 2027 release is out.

**Rule of thumb:** `teleopPeriodic` → `teleop_periodic`. Put a `_` before each capital letter and make it lowercase. The few names that change in other ways are marked **(new name)**.

## Robot lifecycle (`wpilib.TimedRobot`)

| 2026 | 2027 |
| ------ | ------ |
| `robotInit()` | **Removed.** Put setup code in `__init__` |
| `robotPeriodic()` | `robot_periodic()` |
| `disabledInit()` / `disabledPeriodic()` / `disabledExit()` | `disabled_init()` / `disabled_periodic()` / `disabled_exit()` |
| `autonomousInit()` / `autonomousPeriodic()` / `autonomousExit()` | `autonomous_init()` / `autonomous_periodic()` / `autonomous_exit()` |
| `teleopInit()` / `teleopPeriodic()` / `teleopExit()` | `teleop_init()` / `teleop_periodic()` / `teleop_exit()` |
| `testInit()` / `testPeriodic()` / `testExit()` | **(new name)** `utility_init()` / `utility_periodic()` / `utility_exit()` |
| `simulationInit()` / `simulationPeriodic()` | `simulation_init()` / `simulation_periodic()` |
| **Test** mode in the simulator and Driver Station | **(new name)** **Utility** mode |

## Motors

| 2026 | 2027 |
| ------ | ------ |
| `wpilib.PWMSparkMax(0)` | **(moved)** `wpilib_drivers.PWMSparkMax(0)`, after `import wpilib_drivers` |
| `motor.set(speed)` | **(new name)** `motor.set_throttle(speed)` |
| `motor.get()` | **(new name)** `motor.get_throttle()` |
| `motor.stopMotor()` | **(new name)** `motor.set_throttle(0)`. See the note below |
| `motor.setInverted(True)` | `motor.set_inverted(True)` |
| `wpilib.MotorControllerGroup` | Being phased out. Use `motor.add_follower(other_motor)` for PWM motors |

> **Stopping a motor is still changing.** In `2027.0.0a8`, `motor.stop_motor()` and `motor.disable()` both exist. The WPILib `2027.1` beta removes `disable()` too, so our tutorials use `motor.set_throttle(0)`, which works in both.

## Xbox controller (`wpilib.XboxController`)

| 2026 | 2027 |
| ------ | ------ |
| `getLeftX()` / `getLeftY()` / `getRightX()` / `getRightY()` | `get_left_x()` / `get_left_y()` / `get_right_x()` / `get_right_y()` |
| `getLeftTriggerAxis()` / `getRightTriggerAxis()` | **(new name)** `get_left_trigger()` / `get_right_trigger()` |
| `getAButton()` / `getBButton()` / `getXButton()` / `getYButton()` | `get_a_button()` / `get_b_button()` / `get_x_button()` / `get_y_button()` |
| `getAButtonPressed()` | `get_a_button_pressed()` (same pattern for every button) |
| `getLeftBumperButton()` / `getRightBumperButton()` | `get_left_bumper_button()` / `get_right_bumper_button()` |
| `getLeftStickButton()` / `getRightStickButton()` | `get_left_stick_button()` / `get_right_stick_button()` |
| `getBackButton()` | **(new name)** `get_view_button()` |
| `getStartButton()` | **(new name)** `get_menu_button()` |
| `getPOV()` | **(new name)** `get_dpad_up_button()`, `get_dpad_down_button()`, `get_dpad_left_button()`, `get_dpad_right_button()` |

## NetworkTables (`ntcore`)

| 2026 | 2027 |
| ------ | ------ |
| `ntcore.NetworkTableInstance.getDefault()` | `ntcore.NetworkTableInstance.get_default()` |
| `.getTable("Tutorial")` | `.get_table("Tutorial")` |
| `.getDoubleTopic("Motor Speed").publish()` | `.get_double_topic("Motor Speed").publish()` |
| `.getBooleanTopic("A Button").publish()` | `.get_boolean_topic("A Button").publish()` |
| `publisher.set(value)` | `publisher.set(value)` (no change) |
| `wpilib.SmartDashboard.putNumber("name", value)` | **Removed.** Use `telemetry.log("name", value)` after `import telemetry`, or NetworkTables as above |

## Math and timers

| 2026 | 2027 |
| ------ | ------ |
| `wpimath.applyDeadband(x, 0.05)` | `wpimath.apply_deadband(x, 0.05)` |
| `timer.start()` / `timer.restart()` / `timer.get()` / `timer.reset()` | same names, no change |
| `timer.hasElapsed(2)` | `timer.has_elapsed(2)` |
| `wpilib.Timer.getFPGATimestamp()` | **(new name)** `wpilib.Timer.get_monotonic_timestamp()` |

## Tests and the simulator

| 2026 | 2027 |
| ------ | ------ |
| `from pyfrc.tests import *` | **(moved)** `from wpilib.testing.robot_tests import *` |
| `stick.setLeftY(-1.0)` | `stick.set_left_y(-1.0)` |
| `stick.notifyNewData()` | `stick.notify_new_data()` |
| `control.run_robot()` / `control.step_timing(...)` | same names, no change |
| `uv run robotpy sim` / `test` / `add-tests` / `deploy` / `sync` | same commands, no change |

## Silent changes (no error, different numbers)

- Integer timestamps are now in **nanoseconds** (they were microseconds).
- `Rotation2d` angle getters now return **wrapped** angles (for example -180 to 180 degrees).
