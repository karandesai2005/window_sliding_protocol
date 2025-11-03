import random
import time

TOTAL_FRAMES = 10

def gbn_receiver():
    expected_frame = 0

    while expected_frame < TOTAL_FRAMES:
        time.sleep(0.7)
        frame_received = expected_frame

        # Simulate random frame loss
        if random.random() < 0.2:
            print(f"Receiver: Frame {frame_received} lost! Waiting for retransmission...")
            continue

        print(f"Receiver: Frame {frame_received} received correctly.")
        print(f"Receiver: Sending ACK {frame_received}\n")
        expected_frame += 1

    print("Receiver: All frames received successfully!")

if __name__ == "__main__":
    gbn_receiver()

