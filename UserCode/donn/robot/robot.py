####################################################
####################################################
# # Tutorial #3

# import ntcore
# import wpilib

# class MyRobot(wpilib.TimedRobot):
#   def __init__(self) -> None:
#     super().__init__()
#     self.timer = wpilib.Timer()
#     table = ntcore.NetworkTableInstance.get_default().get_table("Tutorials")
#     self.teleop_seconds = table.get_double_topic("Teleop Seconds").publish()
#     self.count = 0

#   def teleop_init(self) -> None:
#     print("Teleop Started")
#     self.timer.restart()

#   def teleop_periodic(self) -> None:
#     self.teleop_seconds.set(self.timer.get())


####################################################
####################################################
# # Tutorial #4

# import ntcore
# import wpilib

# class MyRobot(wpilib.TimedRobot):
#     def __init__(self) -> None:
#         super().__init__()
#         table = ntcore.NetworkTableInstance.get_default().get_table("Tutorials")
#         self.counter_topic = table.get_double_topic("Counter").publish()
#         self.rawCounter_topic = table.get_double_topic("Raw Counter").publish()
#         self.counter = 0
#         self.rawCounter = 0

#     def disabled_init(self) -> None:
#         print("disabled_init")

#     def autonomous_init(self) -> None:
#         print("autonomous_init")

#     def autonomous_exit(self) -> None:
#         print("autonomous_exit")

#     def teleop_init(self) -> None:
#         self.counter = 0
#         self.rawCounter = 0
#         print("teleop_init")

#     def teleop_periodic(self) -> None:
#         self.rawCounter += 1
#         if(self.rawCounter % 50 == 0):
#           self.counter += 1
#           print("counter incremented:", self.counter)

#         self.rawCounter_topic.set(self.rawCounter)
#         self.counter_topic.set(self.counter)
#         #print("teleop_periodic")

#     def teleop_exit(self) -> None:
#         print("final raw count:", self.rawCounter)
#         print("final counter:", self.counter)
#         print("teleop_exit")


####################################################
####################################################
# # Tutorial 5 - Simulator
# import ntcore
# import wpilib
# import wpilib_drivers
# import wpimath

# class MyRobot(wpilib.TimedRobot):
#     def __init__(self) -> None:
#         super().__init__()
#         self.timer = wpilib.Timer()
#         self.controller = wpilib.XboxController(0)
#         self.motor = wpilib_drivers.PWMSparkMax(0)
#         table = ntcore.NetworkTableInstance.get_default().get_table("Tutorial")
#         self.speed_publisher = table.get_double_topic("Motor Speed").publish()        
#         self.teleop_seconds = table.get_double_topic("Teleop Seconds").publish()

#     def teleop_init(self) -> None:
#         print("Teleop Started")
#         self.timer.restart()

#     def robot_periodic(self) -> None:
#         speed = self.motor.get_throttle()
#         self.speed_publisher.set(speed)

#     def teleop_periodic(self) -> None:
#         self.teleop_seconds.set(self.timer.get())
#         speed = -self.controller.get_left_y()
#         speed = wpimath.apply_deadband(speed, 0.05)
#         self.motor.set_throttle(speed)

#     def disabled_init(self) -> None:
#         self.motor.set_throttle(0)
