
# Quantum Random Number Generator
# Project: QRNG using Qiskit

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def generate_quantum_bits(shots=1000):

    """
    Generate binary outcomes using a
    single-qubit quantum circuit.
    """

    # Step 1: Create a circuit with
    # one quantum bit and one classical bit
    qc = QuantumCircuit(1, 1)

    # Step 2: Apply Hadamard gate
    # to create superposition
    qc.h(0)

    # Step 3: Measure the qubit
    qc.measure(0, 0)

    # Step 4: Create quantum simulator
    simulator = AerSimulator()

    # Step 5: Execute the circuit
    # memory=True stores individual shot results
    job = simulator.run(
        qc,
        shots=shots,
        memory=True
    )

    # Step 6: Retrieve simulation results
    result = job.result()

    # Step 7: Get measurement counts
    counts = result.get_counts()

    # Step 8: Get individual binary outcomes
    bitstrings = result.get_memory()

    return counts, bitstrings, qc


# Test the quantum generator
if __name__ == "__main__":

    counts, bits, circuit = generate_quantum_bits(1000)

    print("QUANTUM RANDOM NUMBER GENERATOR")
    print("--------------------------------")

    print("\nQuantum Circuit:")
    print(circuit.draw())

    print("\nMeasurement Results:")
    print(counts)

    print("\nTotal Measurements:", len(bits))
    print("Number of zeros:", counts.get("0", 0))
    print("Number of ones:", counts.get("1", 0))
