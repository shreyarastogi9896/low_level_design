from vehicle import Vehicle
from vehicle_type import VehicleType
from parking_spot import ParkingSpot
from parking_floor import ParkingFloor
from parking_lot import ParkingLot
from fee_strategy import HourlyFeeStrategy
from payment_service import PaymentService
from entry_gate import EntryGate
from exit_gate import ExitGate

parking_lot=ParkingLot(101)
floor1=ParkingFloor(1)
floor1.add_parking_spot(ParkingSpot(1,VehicleType.CAR))
floor1.add_parking_spot(ParkingSpot(2,VehicleType.TRUCK))
floor1.add_parking_spot(ParkingSpot(3,VehicleType.CAR))
floor1.add_parking_spot(ParkingSpot(4,VehicleType.BIKE))
parking_lot.add_parking_floor(floor1)
fee_strategy=HourlyFeeStrategy()
payment_service=PaymentService(fee_strategy)
entry_gate=EntryGate(1,parking_lot)
exit_gate=ExitGate(2,parking_lot,payment_service)

car=Vehicle("UP15AB1234",VehicleType.CAR)

bike=Vehicle("UP15DS5678",VehicleType.BIKE)


ticket1=entry_gate.park_vehicle(car)

ticket2=entry_gate.park_vehicle(bike)

print("Vehicles Parked Successfully!")

amount=exit_gate.checkout(ticket1)
print(f"Parking Fee: ₹{amount}")