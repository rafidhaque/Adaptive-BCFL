import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("experiment_data.csv")

plt.figure(figsize=(10, 5))

# Plot Block Production Speed
plt.plot(df["Time_Elapsed"], df["Instant_TPS"], label="Block Production Rate", color="blue", linewidth=2)

# Add annotations for the "Events"
plt.axvline(x=10, color='red', linestyle='--', alpha=0.5)
plt.text(11, max(df["Instant_TPS"])*0.9, "Attack Starts\n(Mode Switch)", color="red")

plt.axvline(x=40, color='green', linestyle='--', alpha=0.5)
plt.text(41, max(df["Instant_TPS"])*0.9, "Recovery\n(Optimistic)", color="green")

# Formatting
plt.title("System Resilience: Impact of Adaptive Security Mode")
plt.xlabel("Time (seconds)")
plt.ylabel("Throughput (Blocks/sec)")
plt.grid(True, alpha=0.3)
plt.legend()

# Save it
plt.savefig("result_graph.png", dpi=300)
print("Graph saved as result_graph.png")
plt.show()
