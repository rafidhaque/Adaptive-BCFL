import psutil
import time
import csv

# Find the process ID (PID) of your Go app
# You can find this in Task Manager, or hardcode the name "my_blockchain.exe"
process_name = "my_blockchain.exe" 

print("Monitoring...")
with open("metrics.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Time", "CPU_Percent", "RAM_MB"])
    
    while True:
        for proc in psutil.process_iter(['name', 'cpu_percent', 'memory_info']):
            if proc.info['name'] == process_name:
                cpu = proc.info['cpu_percent']
                ram = proc.info['memory_info'].rss / (1024 * 1024) # Convert to MB
                
                print(f"CPU: {cpu}% | RAM: {ram:.2f} MB")
                writer.writerow([time.time(), cpu, ram])
        
        time.sleep(1) # Measure every second