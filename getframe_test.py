
from pysimverse import Drone
import time

drone = Drone()
drone.connect()
print("Connected")
drone.streamon()
time.sleep(3)

for i in range(10):
    data = drone.get_frame()
    print(f"[{i}] type={type(data)}, value={data if not hasattr(data, ' shape') else f'array{data.shape}'}")
    time.sleep(0.2)

drone.streamoff()
