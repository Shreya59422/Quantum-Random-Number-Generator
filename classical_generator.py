
# Classical Random Number Generator
# Project: Quantum Random Number Generator

import random


def generate_classical_bits(shots=1000):
    """
    Generate binary values using Python's
    classical pseudorandom number generator.
    """

    bits = []

    for i in range(shots):
        bit = random.randint(0, 1)
        bits.append(bit)

    return bits


def calculate_counts(bits):
    """
    Count the occurrences of 0 and 1.
    """

    zeros = bits.count(0)
    ones = bits.count(1)

    return {
        "0": zeros,
        "1": ones
    }


# Test the classical generator
if __name__ == "__main__":

    classical_bits = generate_classical_bits(1000)

    counts = calculate_counts(classical_bits)

    print("CLASSICAL RANDOM NUMBER GENERATOR")
    print("---------------------------------")

    print("Total bits:", len(classical_bits))
    print("Number of zeros:", counts["0"])
    print("Number of ones:", counts["1"])

    print("Percentage of zeros:",
          (counts["0"] / 1000) * 100, "%")

    print("Percentage of ones:",
          (counts["1"] / 1000) * 100, "%")
