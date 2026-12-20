# Robot Structure #

## Init And Periodic ##

Everything in our robot code is based to run on two different types of phases, **init** and **periodic**

Everything for **init** runs once right when the robot is enabled. After that everything in **periodic** runs forever in a loop with a frame rate of 0.2 milleseconds.

To learn more about robot init and periodic watch this video:


[![Init and Periodic Video](https://www.youtube.com/watch?v=n8HqPJGFrtA)](https://www.youtube.com/watch?v=n8HqPJGFrtA)



---
## Autonomous and Teleoperated ##
Autonomous and teleoperate are two different ways of providing inputs to our robot. 

In **teleoperated mode**, the robot functions based on information given to the robot from our controller. You can see that code in the inputs file.

In **autonomous mode**, the the robot functions based on information that has been set ahead of time to run in a routine without human input.

In our 2026 code, all of the information about what the robot should be doing, which each subsystem reads in order to operate, is held in a class called **desiredState**.

Therefore, in autonomous mode our code for autos updates desiredState based on our pre planned auto-stages. In teleoperated mode, our inputs file updates desiredState with information from our controllers.

![alt text](Subsystem.jpg)

---
## What is in this folder ##

| Item | What it is |
| ------ | ------------ |
| [src](src/README.md) | The example robot project |
| `Subsystem.jpg` | The picture above |
