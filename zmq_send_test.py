# zmq_send_test.py
import zmq, time

ctx = zmq.Context()
sock = ctx.socket(zmq.PUB)
sock.bind("tcp://*:5557")
time.sleep(0.5)

print("Sending...")
for i in range(30):
    sock.send(b"hello_frame")
    print(f"Sent {i}")
    time.sleep(0.1)
