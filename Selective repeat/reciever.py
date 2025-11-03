import time
import random

TOTAL_FRAMES = 10
WINDOW_SIZE = 4

def selective_repeat_receiver():
    received = [False] * TOTAL_FRAMES
    expected_frame = 0

    while expected_frame < TOTAL_FRAMES:
        time.sleep(0.5)
        frame_num = expected_frame

        # Simulate 20% frame loss
        if random.random() < 0.2:
            print(f"Receiver: Frame {frame_num} lost! Waiting for retransmission...")
            continue

        received[frame_num] = True
        print(f"Receiver: Frame {frame_num} received correctly.")
        print(f"Receiver: Sending ACK {frame_num}\n")

        # Move to next unreceived frame
        while expected_frame < TOTAL_FRAMES and received[expected_frame]:
            expected_frame += 1

    print("Receiver: All frames received successfully!")

if __name__ == "__main__":
    selective_repeat_receiver()
