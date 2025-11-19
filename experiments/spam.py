import requests
import threading
import time
import os

url = "http://localhost:26657/broadcast_tx_async"

def spam_worker(worker_id):
    # Use a Session to reuse TCP connections (Much faster)
    s = requests.Session()
    
    count = 0
    while True:
        # Create a dummy payload
        tx_hex = f"w{worker_id}-{time.time_ns()}".encode('utf-8').hex()
        try:
            s.get(f"{url}?tx=0x{tx_hex}")
            count += 1
            if count % 200 == 0:
                # Print less often to save CPU for spamming
                print(f"Worker {worker_id}: {count} sent")
        except:
            pass

print("Starting SUPER-FIREHOSE (20 threads)...")
# Increase threads to 20 to really hammer it
for i in range(20):
    t = threading.Thread(target=spam_worker, args=(i,))
    t.start()
