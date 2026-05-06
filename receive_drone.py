# recv_drone_test.py
import zmq
import cv2
import numpy as np

ctx = zmq.Context()
sock = ctx.socket(zmq.SUB)
sock.connect("tcp://localhost:5557")
sock.setsockopt_string(zmq.SUBSCRIBE, "")

print("Waiting for frame from mock server...")
while True:
    raw = sock.recv()
    print(f"Got bytes: {len(raw)}")
    frame = cv2.imdecode(np.frombuffer(raw, dtype=np.uint8), cv2.IMREAD_COLOR)
    if frame is not None:
        print(f"Decoded frame shape: {frame.shape}")
        cv2.imshow("Test", frame)
        cv2.waitKey(0)
        break
    else:
        print("Decode failed")
        
