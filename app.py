import os
import signal
import sys
import time

def handle_term(signum, frame):
    print("Received SIGTERM, exiting gracefully...")
    for i in range(5, 0, -1):
        print("Exiting in {} seconds...".format(i))
        time.sleep(1)
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGTERM, handle_term)
    print("Running... (PID: {})".format(os.getpid()))
    while True:
        print("Waiting for signals...")
        time.sleep(1)