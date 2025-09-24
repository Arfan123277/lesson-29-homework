class vehicle:
    def __init__(self,name,maxspeed,mileage):
        self.name = name
        self.maxspeed = maxspeed
        self.mileage = mileage

class Bus(vehicle):
    pass
    school_bus=Bus("school volvo",180,15)
    print("Vehicle Name:",school_bus.name,"Speed:",school_bus.maxspeed,"Mileage:",school_bus.mileage)