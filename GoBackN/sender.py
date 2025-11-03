import time
import random

# Parameters
WINDOW_SIZE = 4
TOTAL_FRAMES = 10
TIMEOUT = 2  # seconds

def send_frame(frame_num):
    print(f"Sender: Sending Frame {frame_num}")
    # Simulate 20% frame loss
    if random.random() < 0.2:
        print(f"Sender: Frame {frame_num} lost!")
        return False
    return True

def gbn_sender():
    base = 0
    next_seq = 0

    while base < TOTAL_FRAMES:
        # Send frames in window
        while next_seq < base + WINDOW_SIZE and next_seq < TOTAL_FRAMES:
            success = send_frame(next_seq)
            next_seq += 1
            time.sleep(0.5)

        # Wait for ACK (simulated)
        time.sleep(TIMEOUT)

        # Randomly simulate ACK loss or success
        if random.random() < 0.2:
            print(f"Sender: Timeout! Resending from Frame {base}")
            next_seq = base
        else:
            ack = next_seq
            base = ack
            print(f"Sender: All frames up to {base-1} acknowledged.\n")

    print("Sender: All frames sent successfully!")

if __name__ == "__main__":
    gbn_sender()

