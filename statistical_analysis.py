import json
import os
from scipy.stats import chisquare


def analyze_distribution(counts, generator_name):
    """
    Analyze the frequency distribution of binary outcomes.
    """

    zeros = counts.get("0", 0)
    ones = counts.get("1", 0)

    total = zeros + ones

    if total == 0:
        raise ValueError("No measurement outcomes were provided.")

    # Calculate percentages
    zero_percentage = (zeros / total) * 100
    one_percentage = (ones / total) * 100

    # Calculate deviation from the expected 50% distribution
    zero_deviation = abs(zero_percentage - 50)
    one_deviation = abs(one_percentage - 50)

    # Expected frequencies under the 50:50 hypothesis
    expected = [total / 2, total / 2]
    observed = [zeros, ones]

    # Chi-square goodness-of-fit test
    chi_statistic, p_value = chisquare(
        f_obs=observed,
        f_exp=expected
    )

    # Display results
    print("\n" + "=" * 45)
    print(f"{generator_name} - STATISTICAL ANALYSIS")
    print("=" * 45)

    print("Total outcomes:", total)

    print("\nFREQUENCY")
    print("Zeros:", zeros)
    print("Ones:", ones)

    print("\nPERCENTAGES")
    print(f"Zeros: {zero_percentage:.2f}%")
    print(f"Ones: {one_percentage:.2f}%")

    print("\nDEVIATION FROM 50%")
    print(f"Zeros: {zero_deviation:.2f} percentage points")
    print(f"Ones: {one_deviation:.2f} percentage points")

    print("\nCHI-SQUARE TEST")
    print(f"Chi-square statistic: {chi_statistic:.4f}")
    print(f"P-value: {p_value:.4f}")

    alpha = 0.05

    if p_value > alpha:
        print("Decision: Fail to reject the null hypothesis.")
        print("The observed distribution is consistent with 50:50")
        print("at the 5% significance level.")
    else:
        print("Decision: Reject the null hypothesis.")
        print("The observed distribution differs significantly")
        print("from 50:50 at the 5% significance level.")

    return {
        "generator": generator_name,
        "zeros": zeros,
        "ones": ones,
        "total": total,
        "zero_percentage": zero_percentage,
        "one_percentage": one_percentage,
        "chi_square": chi_statistic,
        "p_value": p_value
    }



if __name__ == "__main__":

    # Your actual quantum generator results
    quantum_counts = {
        "0": 529,
        "1": 471
    }

    # Import and run the classical generator
    from classical_generator import (
        generate_classical_bits,
        calculate_counts
    )

    classical_bits = generate_classical_bits(1000)
    classical_counts = calculate_counts(classical_bits)

    # Analyze both generators
    quantum_results = analyze_distribution(
        quantum_counts,
        "QUANTUM GENERATOR"
    )

    classical_results = analyze_distribution(
        classical_counts,
        "CLASSICAL GENERATOR"
    )

    # Create outputs folder if it does not exist
    os.makedirs("outputs", exist_ok=True)

    # Save both analysis results
    all_results = {
        "quantum": quantum_results,
        "classical": classical_results
    }

    with open("outputs/statistical_results.json", "w") as file:
        json.dump(all_results, file, indent=4)

    print("\nStatistical results saved successfully!")