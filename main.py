
import json
import csv
import os
import shutil
from datetime import datetime

from classical_generator import (
    generate_classical_bits,
    calculate_counts
)

from quantum_generator import generate_quantum_bits

from statistical_analysis import analyze_distribution


def main():

    print("=" * 55)
    print("QUANTUM RANDOM NUMBER GENERATOR")
    print("COMPLETE PROJECT EXECUTION")
    print("=" * 55)

    shots = 1000

    # Create output folder
    os.makedirs("outputs", exist_ok=True)

    # -----------------------------------
    # STEP 1: Generate Classical Bits
    # -----------------------------------

    print("\nSTEP 1: Generating Classical Random Bits...")

    classical_bits = generate_classical_bits(shots)
    classical_counts = calculate_counts(classical_bits)

    print("Classical generation completed.")
    print("Classical counts:", classical_counts)

    # -----------------------------------
    # STEP 2: Generate Quantum Bits
    # -----------------------------------

    print("\nSTEP 2: Generating Quantum Bits...")

    quantum_counts, quantum_bits, circuit = generate_quantum_bits(shots)

    print("Quantum simulation completed.")
    print("Quantum counts:", quantum_counts)

    # -----------------------------------
    # STEP 3: Statistical Analysis
    # -----------------------------------

    print("\nSTEP 3: Performing Statistical Analysis...")

    quantum_results = analyze_distribution(
        quantum_counts,
        "QUANTUM GENERATOR"
    )

    classical_results = analyze_distribution(
        classical_counts,
        "CLASSICAL GENERATOR"
    )

    # -----------------------------------
    # STEP 4: Save Statistical Results
    # -----------------------------------

    all_results = {
        "quantum": quantum_results,
        "classical": classical_results
    }

    with open(
        "outputs/statistical_results.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(all_results, file, indent=4)

    print("\nStatistical results saved.")

    # -----------------------------------
    # STEP 5: Save Individual Bit Sequences
    # -----------------------------------

    with open(
        "outputs/generated_bits.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Measurement_Number",
            "Quantum_Bit",
            "Classical_Bit"
        ])

        for i in range(shots):

            writer.writerow([
                i + 1,
                int(quantum_bits[i]),
                classical_bits[i]
            ])

    print("Individual bit sequences saved.")

    # -----------------------------------
    # STEP 6: Save Quantum Circuit
    # -----------------------------------

    with open(
        "outputs/quantum_circuit.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(str(circuit.draw()))

    print("Quantum circuit saved.")

    # -----------------------------------
    # STEP 7: Generate Visualization
    # -----------------------------------

    print("\nSTEP 7: Generating Comparison Chart...")

    import visualization

    print("\nAll project steps completed successfully!")

    # -----------------------------------
    # STEP 8: Archive Experiment
    # -----------------------------------

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    experiment_folder = os.path.join(
        "outputs",
        f"experiment_{timestamp}"
    )

    os.makedirs(experiment_folder, exist_ok=True)

    files_to_archive = [
        "statistical_results.json",
        "generated_bits.csv",
        "quantum_circuit.txt",
        "distribution_comparison.png"
    ]

    for filename in files_to_archive:

        source = os.path.join("outputs", filename)

        destination = os.path.join(
            experiment_folder,
            filename
        )

        if os.path.exists(source):
            shutil.copy2(source, destination)

    print("\nExperiment archived successfully!")
    print("Archive location:", experiment_folder)

    print("\n" + "=" * 55)
    print("PROJECT EXECUTION COMPLETED SUCCESSFULLY")
    print("=" * 55)


if __name__ == "__main__":
    main()
