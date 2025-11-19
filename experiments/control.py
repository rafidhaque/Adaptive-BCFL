import requests
import sys

# 1. Define the commands
CMD_PESSIMISTIC = "switch_to_pessimistic"
CMD_OPTIMISTIC  = "switch_to_optimistic"

url = "http://localhost:26657/broadcast_tx_commit"

def send_command(cmd_string):
    # Convert string -> bytes -> hex
    tx_hex = cmd_string.encode('utf-8').hex()
    
    print(f"Sending command: {cmd_string}...")
    response = requests.get(f"{url}?tx=0x{tx_hex}")
    
    # Check if the blockchain accepted it
    if response.status_code == 200:
        print("Success! Blockchain accepted the command.")
        print("Check Terminal 2 (Go App) to see the mode switch.")
    else:
        print(f"Failed: {response.text}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python control.py [pessimistic|optimistic]")
    elif sys.argv[1] == "pessimistic":
        send_command(CMD_PESSIMISTIC)
    elif sys.argv[1] == "optimistic":
        send_command(CMD_OPTIMISTIC)
    else:
        print("Unknown command")