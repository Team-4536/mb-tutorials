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
        print("robotPeriodic")


    def disabledInit(self) -> None:
        self.motor.stopMotor()
        print("disabledInit")

    def autonomousInit(self) -> None:
        print("autonomousInit")

    def autonomousExit(self) -> None:
        print("autonomousExit")

    def teleopInit(self) -> None:
        print("teleopInit")

    def teleopPeriodic(self) -> None:
        print("teleopPeriodic")
        speed = -self.controller.getLeftY()
        speed = wpimath.applyDeadband(speed, 0.05)
        self.motor.set(speed)

    def teleopExit(self) -> None:
        print("teleopExit")