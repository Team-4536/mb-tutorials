####################################################
####################################################
# # Tutorial #3

# import ntcore
# import wpilib

# class MyRobot(wpilib .TimedRobot):
#   def __init__(self) -> None:
#     super().__init__()
#     self.timer = wpilib.Timer()
#     table = ntcore.NetworkTableInstance.getDefault().getTable("Tutorials")
#     self.teleop_seconds = table.getDoubleTopic("Teleop Seconds").publish()
#     self.count = 0

#   def teleopInit(self) -> None:
#     print("Teleop Started")
#     self.timer.restart()

#   def teleopPeriodic(self) -> None:
#     self.teleop_seconds.set(self.timer.get())


####################################################
####################################################
# # Tutorial #4

# import ntcore
# import wpilib

# class MyRobot(wpilib.TimedRobot):
#     def __init__(self) -> None:
#         super().__init__()
#         table = ntcore.NetworkTableInstance.getDefault().getTable("Tutorials")
#         self.counter_topic = table.getDoubleTopic("Counter").publish()
#         self.rawCounter_topic = table.getDoubleTopic("Raw Counter").publish()
#         self.counter = 0
#         self.rawCounter = 0

#     def disabledInit(self) -> None:
#         print("disabledInit")

#     def autonomousInit(self) -> None:
#         print("autonomousInit")

#     def autonomousExit(self) -> None:
#         print("autonomousExit")

#     def teleopInit(self) -> None:
#         self.counter = 0
#         self.rawCounter = 0
#         print("teleopInit")

#     def teleopPeriodic(self) -> None:
#         self.rawCounter += 1
#         if(self.rawCounter % 50 == 0):
#           self.counter += 1
#           print("counter incremented:", self.counter)

#         self.rawCounter_topic.set(self.rawCounter)
#         self.counter_topic.set(self.counter)
#         #print("teleopPeriodic")

#     def teleopExit(self) -> None:
#         print("final raw count:", self.rawCounter)
#         print("final counter:", self.counter)
#         print("teleopExit")


####################################################
####################################################
# # Tutorial 5 - Simulator
# import ntcore
# import wpilib
# import wpimath

# class MyRobot(wpilib.TimedRobot):
#     def __init__(self) -> None:
#         super().__init__()
#         self.timer = wpilib.Timer()
#         self.controller = wpilib.XboxController(0)
#         self.motor = wpilib.PWMSparkMax(0)
#         table = ntcore.NetworkTableInstance.getDefault().getTable("Tutorial")
#         self.speed_publisher = table.getDoubleTopic("Motor Speed").publish()        
#         self.teleop_seconds = table.getDoubleTopic("Teleop Seconds").publish()

#     def teleopInit(self) -> None:
#         print("Teleop Started")
#         self.timer.restart()

#     def robotPeriodic(self) -> None:
#         speed = self.motor.get()
#         self.speed_publisher.set(speed)

#     def teleopPeriodic(self) -> None:
#         self.teleop_seconds.set(self.timer.get())
#         speed = -self.controller.getLeftY()
#         speed = wpimath.applyDeadband(speed, 0.05)
#         self.motor.set(speed)

#     def disabledInit(self) -> None:
#         self.motor.stopMotor()
