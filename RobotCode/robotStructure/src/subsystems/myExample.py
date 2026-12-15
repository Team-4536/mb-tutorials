from subsystems.desiredState import DesiredState
from subsystems.subsystem import Subsystem
from time import sleep


class MyExample(Subsystem):

# Everything defined in this block will run once when 
    def init(self) -> None:
        self.myCounter = 1
        
        

    def periodic(self, ds: DesiredState) -> None:
        self.myCounter += 1
        print(self.myCounter)


    def disabled(self) -> None:
        pass

    def publish(self) -> None:
        pass
