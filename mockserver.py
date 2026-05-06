# mock_server.py
import zmq
import cv2
import numpy as np
import time

context = zmq.Context()

# Video PUB — drone subscribes to this on 5557
video_socket = context.socket(zmq.PUB)
video_socket.bind("tcp://*:5557")

# State PUB — drone subscribes to this on 5556
state_socket = context.socket(zmq.PUB)
state_socket.bind("tcp://*:5556")

# Command SUB — drone BINDS its PUB to 5550, so we CONNECT here
cmd_socket = context.socket(zmq.SUB)
cmd_socket.connect("tcp://localhost:5550")
cmd_socket.setsockopt_string(zmq.SUBSCRIBE, "")

time.sleep(1.0)  # critical: give PUB/SUB time to establish
print("Mock simulator running on ports 5556/5557...")

frame_num = 0
while True:
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    frame[:] = (30, 30, 60)
    cv2.putText(frame, f"FRAME {frame_num}", (80, 240),
                cv2.FONT_HERSHEY_SIMPLEX, 2.0, (0, 255, 120), 3)

    ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
    if ok:
        video_socket.send(buf.tobytes())
        print(f"Sent frame {frame_num}", end="\r")
    else:
        print("Encode failed!")

    # drain commands non-blocking
    try:
        msg = cmd_socket.recv_json(zmq.DONTWAIT)
        print(f"\nCMD: {msg}")
    except zmq.Again:
        pass

    frame_num += 1
    time.sleep(1/30)
