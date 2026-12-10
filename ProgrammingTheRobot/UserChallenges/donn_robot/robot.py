#######################
# Tutorial #3
#######################

# import ntcore
# import wpilib

# class MyRobot(wpilib.TimedRobot):
#     def __init__(self) -> None:
#         super().__init__()
#         self.timer = wpilib.Timer()
#         table = ntcore.NetworkTableInstance.getDefault().getTable("Tutorial")
#         self.teleop_seconds = table.getDoubleTopic("Teleop Seconds").publish()
#         self.teleop_operator = table.getStringTopic("Teleop Operator").publish()

#     def teleopInit(self) -> None:
#         self.teleop_operator.set("Coach Donn")
#         print("Teleop started by Coach Donn")
#         self.timer.restart()

#     def teleopPeriodic(self) -> None:
#         self.teleop_seconds.set(self.timer.get())
        
#     def teleopExit(self) -> None:
#         self.teleop_operator.set("N/A")
#         print("Teleop ended by Coach Donn")


#######################
# Tutorial #4 Robot Lifecycle
#######################

# import wpilib

# class MyRobot(wpilib.TimedRobot):
#     def __init__(self) -> None:
#         super().__init__()
#         self.loops = 0

#     def robotPeriodic(self) -> None:
#         self.loops += 1

#     def disabledInit(self) -> None:
#         pass
#         # print("disabledInit  loops so far:", self.loops)

#     def autonomousInit(self) -> None:
#         print("autonomousInit  loops so far:", self.loops)

#     def autonomousExit(self) -> None:
#         print("autonomousExit  loops so far:", self.loops)

#     def teleopInit(self) -> None:
#         print("teleopInit  loops so far:", self.loops)

#     def teleopPeriodic(self) -> None:
#         if self.loops % 50 == 0:
#             print("teleopPeriodic is still running... loops:", self.loops)

#     def teleopExit(self) -> None:
#         print("teleopExit  Loops Run:", self.loops)

#######################
# Tutorial #5 Simulator
#######################

import ntcore
import wpilib
import wpimath

class MyRobot(wpilib.TimedRobot):
    def __init__(self) -> None:
        super().__init__()
        self.controller = wpilib.XboxController(0)
        self.motor = wpilib.PWMSparkMax(0)
        self.motorRight = wpilib.PWMSparkMax(1)
        table = ntcore.NetworkTableInstance.getDefault().getTable("Tutorial")
        self.speed_publisher = table.getDoubleTopic("Motor Speed").publish()
        self.speed_publisher_right = table.getDoubleTopic("2nd Motor Speed").publish()
        self.buttonPublisher = table.getBooleanTopic("A Button").publish()

        self.timer = wpilib.Timer()
        self.speed = 0
        self.speedRight = 0
        self.buttonPressed = False

    def teleopInit(self) -> None:
        self.timer.restart()

    def robotPeriodic(self) -> None:
        self.speed_publisher.set(self.speed)
        self.speed_publisher_right.set(self.speedRight)
        self.buttonPublisher.set(self.buttonPressed)

    def teleopPeriodic(self) -> None:
        self.buttonPressed = self.controller.getAButton()

        if self.buttonPressed:
            multiplier = 0.5
        else:
            multiplier = 1

        self.speed = -self.controller.getLeftY()
        self.speed = wpimath.applyDeadband(self.speed, 0.05) * multiplier

        self.speedRight = -self.controller.getRightY()
        self.speedRight = wpimath.applyDeadband(self.speedRight, 0.05) * multiplier

        self.motor.set(self.speed)
        self.motorRight.set(self.speedRight)

    def disabledInit(self) -> None:
        self.motor.stopMotor()
        self.motorRight.stopMotor()
