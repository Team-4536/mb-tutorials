# 7. Deploying Code to the Robot

**Deploying** means copying your code onto the robot's computer (the **SystemCore**) and starting it. Then you use the **FIRST Driver Station** to enable the robot and drive it.

> **2027 pre-release:** these steps were written from the RobotPy `2027.0.0a8` deploy tool and the Driver Station documentation. They have not been tried on a team robot yet. Tell a mentor about anything that doesn't match.

> ⚠️ **Safety first.** A real robot is heavy, fast and can hurt people. **Only do this tutorial with a mentor or captain present.** Before every enable:
>
> * The robot is **on blocks** (wheels off the ground), or there is a clear space and a spotter.
> * Everyone near the robot knows it's about to move. Say **"ENABLING!"** loudly.
> * Your hand is ready to disable: **Enter** disables the robot, **Space bar** is the emergency stop. (To clear an emergency stop, hold **Esc + I** for 1 second.)

## Goal

By the end you will have deployed code to the robot, enabled it from the Driver Station, driven it, and seen its printed messages.

## Prerequisites

* [5. Testing Robot Code](../05_TestingRobotCode/testingRobotCode.md). Deploy runs the tests first!
* A laptop with the **FIRST Driver Station** installed ([Tutorial 1, Step 3](../01_RobotLaptopSetup/robotLaptopSetup.md#step-3-driver-station-software))
* A robot (or just a SystemCore on the bench) that has a mentor's OK

***

## Step 1. Before you leave the internet: `sync`

The robot has **no internet**, so the laptop has to download everything the robot needs **first**, while it's still on the MinuteBots wifi. In the folder with `robot.py`:

```bash
uv sync
uv run robotpy sync --no-install
```

* `uv sync` makes sure **your laptop's** `.venv` matches `uv.lock` (so tests run with the right versions).
* `uv run robotpy sync --no-install` downloads what the **SystemCore** needs, using the `[tool.robotpy]` section of `pyproject.toml`.

Run both again whenever `pyproject.toml` changes (a new RobotPy version, or a new component like `commands2` or a motor vendor's library). Remember that a new package has to be in **both** sections of `pyproject.toml` (see [Tutorial 2](../02_FirstRobotProject/firstRobotProject.md)).

## Step 2. Make sure the tests pass

```bash
uv run robotpy test
```

Deploy runs these anyway. It's faster to find problems here.

***

## Step 3. Connect to the robot

Turn the robot on and give the SystemCore time to boot. Then connect **one** of these ways:

| Connection | How | Good for |
| ------------ | ----- | ---------- |
| **USB** | USB cable from the laptop to the SystemCore's USB device port (ask a mentor which one) | Bench work |
| **Ethernet** | Network cable from the laptop to the robot's radio | In the pits |
| **Wifi** | Connect to the robot's wifi network (ask a mentor for its name and password) | Driving around. **No internet** while connected! |

Our team number is **4536**. The deploy tool looks for the robot at `10.45.36.2`, `robot.local`, and the SystemCore's own USB and wifi addresses. Opening <http://robot.local> in a browser shows the SystemCore's web page, which is a quick way to check the connection.

***

## Step 4. Deploy

```bash
uv run robotpy deploy
```

* **The first time** in a project, it asks `Team number or robot hostname:`. Type `4536`. It saves the answer in `.wpilib/wpilib_preferences.json` (the sample project already has this file).
* It runs the tests. If any fail, **it stops and does not deploy**. Fix the code!
* It checks Python and the packages on the SystemCore, and installs anything missing from `pyproject.toml`. It may ask before reinstalling Python or removing packages (or a Java or C++ program that was on the robot). Ask a mentor before answering **yes**. **This can take several minutes the first time** after a SystemCore is set up or the RobotPy version changes. After that it only takes a few seconds.
* It copies your code and restarts the robot program.

When it finishes, you'll see something like `SUCCESS: Deploy was successful!`

> **Never use `--skip-tests` to "fix" a failed deploy.** The tests are failing because your code crashes. If it crashes on the robot, the robot stops working mid-match.

***

## Step 5. Drive with the Driver Station

1. Open the **FIRST Driver Station**.
1. In its settings, make sure the **team number** is `4536`.
1. Check that it shows it is connected to the robot and that the robot code is running.
1. Plug in the Xbox controller. On the gamepad screen, make sure it is in slot **0**. You can tick **Locked** so it stays there.
1. Choose **Teleoperated**.
1. Say **"ENABLING!"** and click **Enable**. Drive carefully.
1. Click **Disable** (or press **Enter**) when you're done.

***

## Step 6. See what the robot prints

`print()` messages from the robot show up in the Driver Station's message window. To also see them in the VS Code terminal, deploy with:

```bash
uv run robotpy deploy --nc
```

`--nc` (NetConsole) keeps showing the robot's output after deploying. Press **CTRL-C** to stop watching. That doesn't stop the robot.

***

## Other useful commands

| Command | What it does |
| --------- | -------------- |
| `uv run robotpy deploy-info` | Shows what code is on the robot: which laptop user deployed it, when, and from which git branch/commit |
| `uv run robotpy undeploy` | Removes our Python code from the robot |
| `uv run robotpy deploy --skip-tests` | Deploys without testing. **Mentor approval only.** |

## Common problems

| What you see | What to try |
| -------------- | ------------- |
| Can't find the robot | Is the robot on and booted? Are you connected to the robot (USB/ethernet/robot wifi), not the school wifi? Try USB. |
| Errors about missing packages, or `sync` | You skipped Step 1 or `pyproject.toml` changed. Get back on the internet and run `uv sync`, then `uv run robotpy sync --no-install`. |
| The Driver Station shows no robot code after deploying | Our code crashed on the robot. Read the Driver Station messages (or deploy with `--nc`) and look for a traceback. |
| The controller doesn't show up | Plug it in while disabled, then press **Left Ctrl** to refresh the list. |
| Robot enables but nothing moves | Is the controller in slot 0? Are you in TeleOperated? Do the motor CAN IDs and SmartIO ports in the code match the robot? |

***

## Challenge

With a mentor or captain watching:

1. Deploy the controller robot from [Tutorial 4](../04_Simulator/simulator.md) (or this season's robot code from your branch).
1. Enable in teleop and drive.
1. Run `uv run robotpy deploy-info` and show that **your branch** is the one on the robot.

🎉 **You're done with Programming the Robot!** Next, find a robot code issue on GitHub and assign yourself to it (see the [using GitHub tutorial](../../using%20GitHub%20tutorial.md)).
