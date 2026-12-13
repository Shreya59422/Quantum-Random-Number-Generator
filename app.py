
import streamlit as st
import matplotlib.pyplot as plt
import csv
import io
import json

from classical_generator import (
    generate_classical_bits,
    calculate_counts
)

from quantum_generator import generate_quantum_bits

from statistical_analysis import analyze_distribution


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Quantum Random Number Generator",
    page_icon="⚛️",
    layout="wide"
)


# -----------------------------------------
# APPLICATION HEADER
# -----------------------------------------

st.title("⚛️ Quantum Random Number Generator")

st.subheader(
    "Quantum vs Classical Randomness Analysis"
)

st.write(
    """
    This application generates binary outcomes using a
    Qiskit quantum circuit simulator and Python's classical
    pseudorandom number generator.

    It compares their distributions using frequency analysis
    and the Chi-square goodness-of-fit test.
    """
)

st.info(
    "Note: Quantum outcomes are generated using Qiskit Aer "
    "simulation, not a physical quantum processor."
)


# -----------------------------------------
# SIDEBAR SETTINGS
# -----------------------------------------

st.sidebar.header("Experiment Settings")

shots = st.sidebar.number_input(
    "Number of measurements",
    min_value=100,
    max_value=10000,
    value=1000,
    step=100
)

st.sidebar.write(
    "Both generators will use the same number of outcomes."
)


# -----------------------------------------
# EXPERIMENT EXECUTION
# -----------------------------------------

if st.button("Run Randomness Experiment", type="primary"):

    with st.spinner("Running quantum and classical generators..."):

        # Generate classical bits
        classical_bits = generate_classical_bits(int(shots))
        classical_counts = calculate_counts(classical_bits)

        # Generate quantum bits
        quantum_counts, quantum_bits, circuit = (
            generate_quantum_bits(int(shots))
        )

        # Statistical analysis
        quantum_results = analyze_distribution(
            quantum_counts,
            "QUANTUM GENERATOR"
        )

        classical_results = analyze_distribution(
            classical_counts,
            "CLASSICAL GENERATOR"
        )

        # Save results in session state
        st.session_state["experiment"] = {
            "quantum_counts": quantum_counts,
            "classical_counts": classical_counts,
            "quantum_bits": quantum_bits,
            "classical_bits": classical_bits,
            "quantum_results": quantum_results,
            "classical_results": classical_results,
            "circuit": str(circuit.draw()),
            "shots": int(shots)
        }


# -----------------------------------------
# DISPLAY EXPERIMENT RESULTS
# -----------------------------------------

if "experiment" in st.session_state:

    experiment = st.session_state["experiment"]

    quantum = experiment["quantum_results"]
    classical = experiment["classical_results"]

    st.success("Experiment completed successfully!")

    st.divider()

    # -------------------------------------
    # METRIC CARDS
    # -------------------------------------

    st.header("1. Measurement Results")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Quantum Simulator")

        st.metric(
            "Zeros",
            quantum["zeros"]
        )

        st.metric(
            "Ones",
            quantum["ones"]
        )

        st.metric(
            "Zero Percentage",
            f'{quantum["zero_percentage"]:.2f}%'
        )

        st.metric(
            "P-value",
            f'{quantum["p_value"]:.4f}'
        )

    with col2:

        st.subheader("Classical PRNG")

        st.metric(
            "Zeros",
            classical["zeros"]
        )

        st.metric(
            "Ones",
            classical["ones"]
        )

        st.metric(
            "Zero Percentage",
            f'{classical["zero_percentage"]:.2f}%'
        )

        st.metric(
            "P-value",
            f'{classical["p_value"]:.4f}'
        )

    st.caption(
        f'Total measurements per generator: {experiment["shots"]}'
    )

    st.divider()

    # -------------------------------------
    # QUANTUM CIRCUIT
    # -------------------------------------

    st.header("2. Quantum Circuit")

    st.code(
        experiment["circuit"],
        language="text"
    )

    st.write(
        "The circuit applies a Hadamard gate to one qubit "
        "and measures the result into one classical bit."
    )

    st.divider()

    # -------------------------------------
    # DISTRIBUTION CHART
    # -------------------------------------

    st.header("3. Quantum vs Classical Comparison")

    categories = ["0 (Zero)", "1 (One)"]

    quantum_values = [
        quantum["zero_percentage"],
        quantum["one_percentage"]
    ]

    classical_values = [
        classical["zero_percentage"],
        classical["one_percentage"]
    ]

    x = [0, 1]
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))

    bars1 = ax.bar(
        [i - width / 2 for i in x],
        quantum_values,
        width,
        label="Quantum Simulator"
    )

    bars2 = ax.bar(
        [i + width / 2 for i in x],
        classical_values,
        width,
        label="Classical PRNG"
    )

    ax.axhline(
        y=50,
        linestyle="--",
        label="Expected 50%"
    )

    for bars in [bars1, bars2]:

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 0.5,
                f"{height:.1f}%",
                ha="center"
            )

    ax.set_title("Quantum vs Classical Random Bit Distribution")
    ax.set_xlabel("Binary Outcomes")
    ax.set_ylabel("Percentage (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylim(0, 60)
    ax.legend()
    ax.grid(axis="y", linestyle=":", alpha=0.5)

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    # -------------------------------------
    # STATISTICAL ANALYSIS
    # -------------------------------------

    st.header("4. Chi-Square Statistical Analysis")

    st.write("Significance level: α = 0.05")

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        st.subheader("Quantum Simulator")

        st.write(
            f'Chi-square statistic: {quantum["chi_square"]:.4f}'
        )

        st.write(
            f'P-value: {quantum["p_value"]:.4f}'
        )

        if quantum["p_value"] > 0.05:
            st.success("Fail to reject H₀")
        else:
            st.warning("Reject H₀")

    with result_col2:

        st.subheader("Classical PRNG")

        st.write(
            f'Chi-square statistic: {classical["chi_square"]:.4f}'
        )

        st.write(
            f'P-value: {classical["p_value"]:.4f}'
        )

        if classical["p_value"] > 0.05:
            st.success("Fail to reject H₀")
        else:
            st.warning("Reject H₀")

    st.caption(
        "The Chi-square test evaluates compatibility with a 50:50 "
        "distribution. It does not prove true randomness or "
        "independence."
    )

    st.divider()

    # -------------------------------------
    # DOWNLOAD RESULTS
    # -------------------------------------

    st.header("5. Download Experiment Results")

    # CSV download
    csv_buffer = io.StringIO()

    writer = csv.writer(csv_buffer)

    writer.writerow([
        "Measurement_Number",
        "Quantum_Bit",
        "Classical_Bit"
    ])

    for i in range(experiment["shots"]):

        writer.writerow([
            i + 1,
            int(experiment["quantum_bits"][i]),
            experiment["classical_bits"][i]
        ])

    st.download_button(
        "Download Measurement Data (CSV)",
        data=csv_buffer.getvalue(),
        file_name="generated_bits.csv",
        mime="text/csv"
    )

    # JSON download
    json_results = {
        "quantum": quantum,
        "classical": classical
    }

    st.download_button(
        "Download Statistical Results (JSON)",
        data=json.dumps(json_results, indent=4),
        file_name="statistical_results.json",
        mime="application/json"
    )

    st.divider()

    st.caption(
        "Developed using Python, Qiskit, Qiskit Aer, "
        "SciPy, Matplotlib and Streamlit."
    )

else:

    st.info(
        "Choose the number of measurements in the sidebar "
        "and click 'Run Randomness Experiment' to begin."
    )
