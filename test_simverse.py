from pysimverse import Drone
import cv2
import threading
import time

drone = Drone()
drone.connect()
print("Connected!")
drone.streamon()

latest_frame = None
frame_lock = threading.Lock()
running = True

def frame_reader():
    global latest_frame, running
    while running:
        try:
            data = drone.get_frame()
            if data is None:
                time.sleep(0.05)
                continue

            frame = data[0] if isinstance(data, tuple) else data

            # Guard: frame itself may be None or invalid
            if frame is None:
                time.sleep(0.05)
                continue

            copied = frame.copy()  # only copy after confirmed not-None

            with frame_lock:
                latest_frame = copied

        except Exception as e:
            print("Frame thread error:", e)
            time.sleep(0.1)  # back off on any error, don't spin

thread = threading.Thread(target=frame_reader, daemon=True)
thread.start()

# Everything from here is inside try/finally so Ctrl+C always cleans up
try:
    # Poll for first valid frame
    print("Waiting for stream...")
    timeout = time.time() + 15
    while True:
        with frame_lock:
            ready = latest_frame is not None
        if ready:
            print("Stream ready.")
            break
        if time.time() > timeout:
            print("Warning: stream not ready after 15s, continuing anyway")
            break
        time.sleep(0.05)

    # Main display loop
    while True:
        with frame_lock:
            raw = latest_frame

        if raw is None:
            time.sleep(0.05)
            continue

        # Guard copy here too — thread could zero it between read and copy
        try:
            frame = raw.copy()
        except AttributeError:
            time.sleep(0.05)
            continue

        cv2.imshow("Drone (Stable Pipeline)", frame)

        rc_data = {
            'left_right': None,
            'forward_backward': None,
            'up_down': None,
            'yaw': None,
            'cameraangle': None,
            'streamon': True,
            'color': {'red': None, 'green': None, 'blue': None}
        }

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    running = False
    thread.join(timeout=1.5)
    drone.streamoff()
    cv2.destroyAllWindows()
    print("Disconnected safely")
