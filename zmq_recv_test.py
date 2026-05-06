# zmq_recv_test.py
import zmq

ctx = zmq.Context()
sock = ctx.socket(zmq.SUB)
sock.connect("tcp://localhost:5557")
sock.setsockopt_string(zmq.SUBSCRIBE, "")

print("Waiting for messages...")
for i in range(30):
    msg = sock.recv()
    print(f"Got: {msg}")
