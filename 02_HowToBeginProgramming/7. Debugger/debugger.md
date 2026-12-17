# Debugger tutorial

The debugger when ran, goes through your code and shows how it is interpreted by the computer.

## before you start: pick your Python

VS Code has to know which Python to use. Press **CTRL-SHIFT-P** (**CMD-SHIFT-P** on macOS) and run **Python: Select Interpreter**.

Pick Python 3.14. If it isn't listed, run `uv python find 3.14` in a terminal, then choose **Enter interpreter path...** and paste what it printed.

## how to run the debugger

<img align="left" width="72" height="80" alt="Screenshot 2026-11-12 153914" src="https://github.com/user-attachments/assets/5649c7d2-3743-472d-85e1-516c095be3e4" />
<br>
  <--- go to this icon
<br>
<br>
<br>
<img align="left" width="347.01" height="75" alt="Screenshot 2026-11-12 153924" src="https://github.com/user-attachments/assets/3628a711-efb0-4fcf-abc7-060f4348f250" />
<br>
  <--- press this button to start
<br>
<br>
<br>

## understanding the debugger

### breakpoints

stops the programing from continuing to run when using the debugger.
you use breakpoints when you need to understand why a piece of code is failing by using the built in functions described more later.

on the side of your screen, you will see suggested breakpoints and any breakpoints already selected
<br>
<br>
<img width="346.27" height="185" alt="Screenshot 2026-11-12 154003" src="https://github.com/user-attachments/assets/654d1b5a-9a8f-49ca-9953-2cdf5fca0373" />
<br>
<br>
<br>

<img align="left" width="72" height="334.295" alt="Screenshot 2026-11-12 154020" src="https://github.com/user-attachments/assets/1875f2ba-11f2-4e43-a399-a9e3bc82f191" />
<br>
<br>
   <---- this is where you add break points.
 <br>
 <br>
 <br>
 <br>
 toggle your mouse to the left of the number of the line you want to stop, press down, and it'll show up red
<br>
<br>
<br>
<br>
<br>
<br>
<br>
<br>

### debugging bar

 when debugging, a bar will appear on the top near the file tabs, there are six buttons:

- the two lines pauses the program or if it shows a line and triangle it'll resume the program.
- the dot with the arrow going over it in a half circle (step over) runs to the next line of code and stops.
- the dot with the arrow pointing down to it (step into) will run to the next line of code that's ran. so if its calling a function from another file, the debugger brings you to that function.
- the dot with the arrow pointing up away from it (step out) runs the rest of a function and returns to the code that called it.
- the green arrow that goes in a circle restarts the program.
- the red square stops the program

<br>
<img width="456" height="84" alt="Screenshot 2026-11-12 154033" src="https://github.com/user-attachments/assets/872e01a6-779a-424e-96de-4be6d5173b90" />
<br>

### viewing the debugger in action

<br>
when stopped, it'll highlight the line its viewing, then to the right it'll print in faint font the details of the code, and also print in the terminal as it would normally.
<br>
<img width="797" height="117" alt="Screenshot 2026-11-12 154048" src="https://github.com/user-attachments/assets/19d8d1ec-abd5-49e9-bda5-f3471575a709" />
<br>
<br>

## Challenge problem

<br>
 open your copy of [7practice.py](7practice.py) (see "Save your work" below) and run through the debugger to find the issue and fix the code.
 <br>

## Save your work

Copy [7practice.py](7practice.py) into your `UserSubmissions/yourName/pythonBasics` folder, and do the practice in your copy, not in this folder. When you finish, commit and sync ([Clone and Branch, Step 4](../00_CloneAndBranch/cloneAndBranch.md#step-4-save-your-work-commit-and-push)).
