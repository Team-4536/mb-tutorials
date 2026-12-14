# Simulator help: using your keyboard as an Xbox controller

No Xbox controller? You can set up the simulator so your keyboard has **every** stick, trigger, button and D-pad direction. Then you can finish the rest of the tutorials in the simulator without a controller.

Do this after [Step 2 of Running the Simulator](simulator.md#step-2-start-the-simulator), with the simulator open.

> The keyboard only works in the **simulator**. To drive the real robot you still need a real controller.

***

## Step 1. Connect Keyboard 0

1. Drag **Keyboard 0** from **System Joysticks** onto **Joystick[0]** in the **Joysticks** window.
1. Open **DS --> Keyboard 0 Settings** from the menu at the top. The window has three sections: **Axes**, **Buttons** and **POVs**.

## How to change a key

Each setting shows the key it uses now, or **(None)**.

1. Click the key name. It changes to **(press key)**.
1. Press the key you want.

A key can only do one job. If you give a key a new job, the simulator removes it from the old one. **Clear** removes a key without adding another.

## Step 2. Set up the 6 axes

An **axis** is a number that moves smoothly: a stick direction or a trigger. An Xbox controller has 6, and Keyboard 0 starts with only 3.

In the **Axes** section, change **Count** to **6**. Then set each axis. Go in order, from Axis 0 to Axis 5.

| Axis | Xbox control | Increase | Decrease | Code |
| ------ | -------------- | ---------- | ---------- | ------ |
| Axis 0 | Left stick, left/right | **D** | **A** | `getLeftX()` |
| Axis 1 | Left stick, up/down | **S** | **W** | `getLeftY()` |
| Axis 2 | Left trigger | **E** | (None) | `getLeftTriggerAxis()` |
| Axis 3 | Right trigger | **R** | (None) | `getRightTriggerAxis()` |
| Axis 4 | Right stick, left/right | **L** | **J** | `getRightX()` |
| Axis 5 | Right stick, up/down | **K** | **I** | `getRightY()` |

Axis 0 and Axis 1 are already correct.

For **all 6** axes, check that **Key Rate** is **0.05**, **Decay Rate** is **0.05** and **Max Absolute Value** is **1**.

* **Axis 2 needs this change.** It starts with a Key Rate of 0.01 and a Decay Rate of 0, so it stays where you leave it instead of springing back.
* **Key Rate** is how fast the value moves while you hold the key. **Decay Rate** is how fast it returns to 0 when you let go.
* **W is up, but it makes a negative number.** A real controller does the same, which is why the code says `-self.controller.getLeftY()`.
* **Triggers have no Decrease key** because a real trigger only goes from 0 to 1.

## Step 3. Set up the 10 buttons

In the **Buttons** section, change **Count** to **10**.

| Button | Xbox control | Key | Code |
| -------- | -------------- | ----- | ------ |
| Button 1 | A | **Z** | `getAButton()` |
| Button 2 | B | **X** | `getBButton()` |
| Button 3 | X | **C** | `getXButton()` |
| Button 4 | Y | **V** | `getYButton()` |
| Button 5 | Left bumper | **Q** | `getLeftBumperButton()` |
| Button 6 | Right bumper | **O** | `getRightBumperButton()` |
| Button 7 | Back | **B** | `getBackButton()` |
| Button 8 | Start | **N** | `getStartButton()` |
| Button 9 | Press the left stick | **F** | `getLeftStickButton()` |
| Button 10 | Press the right stick | **H** | `getRightStickButton()` |

Buttons 1 to 4 are already correct. Notice that the **X** button is the **C** key, and the **X** key is the **B** button.

## Step 4. Set up the D-pad

The D-pad is called the **POV** in code. `getPOV()` returns an angle, or **-1** when nothing is pressed.

Keyboard 0 starts with the D-pad on the number pad. Many laptops don't have one, so use the arrow keys. In the **POVs** section, open **POV 0** and set:

| Setting | D-pad direction | Key | `getPOV()` |
| --------- | ----------------- | ----- | ------------ |
| 0 deg | Up | **Up arrow** | `0` |
| 90 deg | Right | **Right arrow** | `90` |
| 180 deg | Down | **Down arrow** | `180` |
| 270 deg | Left | **Left arrow** | `270` |

Leave the diagonal settings (45, 135, 225 and 315) alone.

## Step 5. Check your work

You don't need any code for this. Look at **Joystick[0]** in the **Joysticks** window, then press each key and check that the matching axis, button or POV changes.

| Hold this | You should see |
| ----------- | ---------------- |
| **W**, then **S** | Axis 1 goes toward -1, then toward 1 |
| **E**, then **R** | Axis 2, then Axis 3, goes to 1 and returns to 0 when you let go |
| **I**, then **K** | Axis 5 goes toward -1, then toward 1 |
| **Z** | Button 1 lights up |
| **Up arrow** | The POV shows up (0 degrees) |

***

## Saving your setup

The simulator saves your keys in `simgui-ds.json`, next to the `robot.py` you ran. They will still be there next time.

Each project folder has its own copy. To reuse your keys in another project, close the simulator and copy `simgui-ds.json` into that folder.

## Common problems

| What you see | What to do |
| -------------- | ------------ |
| Keys do nothing | Click inside the simulator window first. It only reads the keyboard while it is selected, not while you are typing in VS Code. |
| Values change in **Joysticks** but the motor doesn't move | In **Robot State**, click **Teleoperated**. |
| `Warning: Joystick Button ... missing` or `Joystick Axis ... missing` | Keyboard 0 is not on **Joystick[0]**, or a **Count** is too low. |
| A key that worked before stopped working | You gave that key another job. Set it again. |
| Holding several keys at once misses one | Many laptop keyboards can't read every combination. Try fewer keys, or borrow a controller. |

**Back to:** [Running the Simulator](simulator.md#step-3-connect-a-controller)
