import time
import random

# Parameters
WINDOW_SIZE = 4
TOTAL_FRAMES = 10
TIMEOUT = 2  # seconds

# To keep track of acknowledgments
acks = [False] * TOTAL_FRAMES

def send_frame(frame_num):
    print(f"Sender: Sending Frame {frame_num}")
    # Simulate 20% frame loss
    if random.random() < 0.2:
        print(f"Sender: Frame {frame_num} lost!")
        return False
    return True

def selective_repeat_sender():
    base = 0

    while base < TOTAL_FRAMES:
        # Send frames in the window
        for i in range(base, min(base + WINDOW_SIZE, TOTAL_FRAMES)):
            if not acks[i]:
                send_frame(i)
                time.sleep(0.3)

        # Wait for ACKs (simulate ACK reception)
        time.sleep(TIMEOUT)

        for i in range(base, min(base + WINDOW_SIZE, TOTAL_FRAMES)):
            if not acks[i]:
                if random.random() < 0.8:  # 80% chance ACK received
                    print(f"Sender: ACK {i} received")
                    acks[i] = True
                else:
                    print(f"Sender: Timeout for Frame {i}, resending...")
                    send_frame(i)

        # Slide the window forward
        while base < TOTAL_FRAMES and acks[base]:
            base += 1
        print(f"\nSender: Window slides to start from Frame {base}\n")

    print("Sender: All frames sent and acknowledged successfully!")

if __name__ == "__main__":
    selective_repeat_sender()
