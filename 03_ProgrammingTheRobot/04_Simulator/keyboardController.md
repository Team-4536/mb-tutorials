# Simulator help: using your keyboard as an Xbox controller

No Xbox controller? You can set up the simulator so your keyboard has **every** stick, trigger, button and D-pad direction. Then you can finish the rest of the tutorials in the simulator without a controller.

> ⚠️ **2027 pre-release:** 2027 changed the order of the axes and the numbers of the buttons. The numbers below come from the RobotPy `2027.0.0a8` library, but these clicks have **not** been checked in the 2027 simulator window yet. If a menu or box looks different, tell a mentor.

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

An **axis** is a number that moves smoothly: a stick direction or a trigger. An Xbox controller has 6.

In the **Axes** section, change **Count** to **6**. Then set each axis.

| Axis | Xbox control | Increase | Decrease | Code |
| ------ | -------------- | ---------- | ---------- | ------ |
| Axis 0 | Left stick, left/right | **D** | **A** | `get_left_x()` |
| Axis 1 | Left stick, up/down | **S** | **W** | `get_left_y()` |
| Axis 2 | Right stick, left/right | **L** | **J** | `get_right_x()` |
| Axis 3 | Right stick, up/down | **K** | **I** | `get_right_y()` |
| Axis 4 | Left trigger | **E** | (None) | `get_left_trigger()` |
| Axis 5 | Right trigger | **R** | (None) | `get_right_trigger()` |

For **all 6** axes, check that **Key Rate** is **0.05**, **Decay Rate** is **0.05** and **Max Absolute Value** is **1**.

* **Key Rate** is how fast the value moves while you hold the key. **Decay Rate** is how fast it returns to 0 when you let go. With a Decay Rate of 0 it stays where you leave it.
* **W is up, but it makes a negative number.** A real controller does the same, which is why the code says `-self.controller.get_left_y()`.
* **Triggers have no Decrease key** because a real trigger only goes from 0 to 1.

## Step 3. Set up the buttons

In the **Buttons** section, change **Count** to **15**. The library counts buttons from **0**. If the simulator's list starts at 1, the A button is the first one in the list.

| Button | Xbox control | Key | Code |
| -------- | -------------- | ----- | ------ |
| 0 | A | **Z** | `get_a_button()` |
| 1 | B | **X** | `get_b_button()` |
| 2 | X | **C** | `get_x_button()` |
| 3 | Y | **V** | `get_y_button()` |
| 4 | View (was Back) | **B** | `get_view_button()` |
| 5 | Xbox (guide) | (None) | `get_xbox_button()` |
| 6 | Menu (was Start) | **N** | `get_menu_button()` |
| 7 | Press the left stick | **F** | `get_left_stick_button()` |
| 8 | Press the right stick | **H** | `get_right_stick_button()` |
| 9 | Left bumper | **Q** | `get_left_bumper_button()` |
| 10 | Right bumper | **O** | `get_right_bumper_button()` |
| 11 | D-pad up | **Up arrow** | `get_dpad_up_button()` |
| 12 | D-pad down | **Down arrow** | `get_dpad_down_button()` |
| 13 | D-pad left | **Left arrow** | `get_dpad_left_button()` |
| 14 | D-pad right | **Right arrow** | `get_dpad_right_button()` |

In 2027 `XboxController` reads the D-pad as four buttons, not as a POV angle.

## Step 4. Check your work

You don't need any code for this. Look at **Joystick[0]** in the **Joysticks** window, then press each key and check that the matching axis or button changes.

| Hold this | You should see |
| ----------- | ---------------- |
| **W**, then **S** | Axis 1 goes toward -1, then toward 1 |
| **E**, then **R** | Axis 4, then Axis 5, goes to 1 and returns to 0 when you let go |
| **I**, then **K** | Axis 3 goes toward -1, then toward 1 |
| **Z** | The first button lights up |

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
