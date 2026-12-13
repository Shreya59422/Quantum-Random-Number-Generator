
import json
import os
import matplotlib.pyplot as plt


# Load statistical results
with open("outputs/statistical_results.json", "r") as file:
    results = json.load(file)


# Extract percentages
quantum_zero = results["quantum"]["zero_percentage"]
quantum_one = results["quantum"]["one_percentage"]

classical_zero = results["classical"]["zero_percentage"]
classical_one = results["classical"]["one_percentage"]


# Prepare chart data
categories = ["0 (Zero)", "1 (One)"]

quantum_values = [quantum_zero, quantum_one]
classical_values = [classical_zero, classical_one]


# Set bar positions
x = range(len(categories))
width = 0.35


# Create the comparison chart
plt.figure(figsize=(9, 6))

bars1 = plt.bar(
    [i - width / 2 for i in x],
    quantum_values,
    width,
    label="Quantum Simulator"
)

bars2 = plt.bar(
    [i + width / 2 for i in x],
    classical_values,
    width,
    label="Classical PRNG"
)


# Add expected 50% reference line
plt.axhline(
    y=50,
    linestyle="--",
    label="Expected 50%"
)


# Add percentage labels above bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 0.5,
            f"{height:.1f}%",
            ha="center"
        )


# Chart formatting
plt.title("Quantum vs Classical Random Bit Distribution")
plt.xlabel("Binary Outcomes")
plt.ylabel("Percentage (%)")
plt.xticks(list(x), categories)
plt.ylim(0, 60)
plt.legend()
plt.grid(axis="y", linestyle=":", alpha=0.5)

plt.tight_layout()


# Save chart
os.makedirs("outputs", exist_ok=True)

plt.savefig(
    "outputs/distribution_comparison.png",
    dpi=300
)

print("Comparison chart saved successfully!")
print("Location: outputs/distribution_comparison.png")

plt.show()
