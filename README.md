# Quantum Random Number Generator Using Qiskit

A beginner-level quantum computing project that demonstrates how quantum measurement can generate random binary outcomes. This project uses **Qiskit and Python** to simulate a quantum random number generator and compares its output distribution with a classical pseudorandom number generator.

<p align="center">

**Live Application:** https://quantum-random-number-generator01.streamlit.app/

**GitHub Repository:** https://github.com/Shreya59422/Quantum-Random-Number-Generator

</p>

---

## 1. Project Overview

Random numbers are widely used in computing, simulations, statistical analysis, and security-related applications.

Traditional computers generally generate pseudorandom numbers using deterministic algorithms. Quantum computing introduces a different approach: quantum measurement can produce probabilistic outcomes.

This project demonstrates a simple quantum random number generation process using a single qubit, a Hadamard gate, and measurement.

The quantum simulator generates binary outcomes (0 and 1), which are statistically compared with numbers generated using Python's classical random module.

## 2. Project Objectives

- Understand the fundamentals of quantum computing.
- Implement a single-qubit quantum circuit using Qiskit.
- Generate binary outcomes using a Hadamard gate and measurement.
- Generate classical pseudorandom binary values using Python.
- Compare the output distributions of both generators.
- Apply statistical analysis using the Chi-square goodness-of-fit test.
- Visualize and interpret the experimental results.
- Develop an interactive dashboard using Streamlit.

## 3. Quantum Computing Concepts Used

### Qubit

A qubit is the basic unit of quantum information. Unlike a classical bit, which is either 0 or 1, a qubit can exist in a superposition of states.

### Hadamard Gate

The Hadamard gate creates an equal superposition when applied to an initial qubit state of |0⟩.

Mathematically:

H|0⟩ = (|0⟩ + |1⟩) / √2

This gives the following measurement probabilities:

- Probability of measuring 0 = 50%
- Probability of measuring 1 = 50%

### Quantum Measurement

Measurement converts the qubit's quantum state into a classical binary outcome, either 0 or 1.

## 4. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Qiskit | Quantum circuit creation |
| Qiskit Aer | Quantum circuit simulation |
| NumPy | Numerical operations |
| SciPy | Statistical hypothesis testing |
| Matplotlib | Data visualization |
| Streamlit | Interactive web application |
| VS Code | Development environment |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Application deployment |

## 5. Project Methodology

The project follows these steps:

1. Initialize a single qubit in the state |0⟩.
2. Apply a Hadamard gate to create an equal superposition.
3. Measure the qubit to obtain a binary outcome.
4. Execute the circuit using Qiskit AerSimulator.
5. Repeat the measurement for the selected number of shots.
6. Generate the same number of classical binary values using Python's `random` module.
7. Calculate the frequency and percentage of zeros and ones.
8. Apply the Chi-square goodness-of-fit test against an expected 50:50 distribution.
9. Compare and visualize the results using Matplotlib.
10. Display the experiment results through an interactive Streamlit dashboard.

## 6. Statistical Analysis

The project uses the **Chi-square goodness-of-fit test** to examine whether the observed binary outcomes are consistent with an expected equal distribution.

Expected distribution for 1,000 measurements:

- Expected zeros: 500
- Expected ones: 500

The Chi-square statistic is calculated using:

χ² = Σ (Observed − Expected)² / Expected

### Hypothesis

- **Null hypothesis (H₀):** The observed distribution is consistent with an equal 50:50 distribution.
- **Alternative hypothesis (H₁):** The observed distribution differs from an equal 50:50 distribution.

Significance level: α = 0.05

Interpretation:

- If p-value > 0.05, fail to reject the null hypothesis.
- If p-value ≤ 0.05, reject the null hypothesis.

The test evaluates the observed frequency distribution; it does not independently establish that a sequence is truly random or that its outcomes are independent.

## 7. Sample Experimental Results

The following results are from one integrated execution of the project with 1,000 measurements.

| Metric | Quantum Simulator | Classical Generator |
|---|---:|---:|
| Total measurements | 1,000 | 1,000 |
| Zeros | 502 | 481 |
| Ones | 498 | 519 |
| Zero percentage | 50.2% | 48.1% |
| One percentage | 49.8% | 51.9% |
| Chi-square statistic | 0.0160 | 1.4440 |
| P-value | 0.8993 | 0.2295 |

### Observations

- The quantum simulator produced a distribution close to the expected 50:50 ratio.
- The classical generator also produced a distribution reasonably close to 50:50 in this run.
- Both p-values were greater than 0.05.
- Therefore, for this particular experiment, neither result provided sufficient evidence to reject the equal-distribution null hypothesis.

**Note:** Results change between executions because new samples are generated. These figures are an example from one recorded run, not fixed outputs.

## 8. Application Features

The Streamlit application provides an interactive interface to:

- Select the number of measurements.
- Generate quantum binary outcomes.
- Generate classical pseudorandom binary outcomes.
- View the number and percentage of zeros and ones.
- View the quantum circuit.
- Compare both distributions through a chart.
- Examine Chi-square statistics and p-values.
- Download experiment results in CSV and JSON formats.

## 9. Project Structure

```text
Quantum-Random-Number-Generator/
│
├── main.py
├── classical_generator.py
├── quantum_generator.py
├── statistical_analysis.py
├── visualization.py
├── streamlit_app.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
└── outputs/
    ├── statistical_results.json
    ├── generated_bits.csv
    ├── quantum_circuit.txt
    ├── distribution_comparison.png
    │
    └── experiment_YYYYMMDD_HHMMSS/
```

## 10. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/Shreya59422/Quantum-Random-Number-Generator.git
```

### Step 2: Navigate to the project directory

```bash
cd Quantum-Random-Number-Generator
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the integrated experiment

```bash
python main.py
```

### Step 7: Launch the Streamlit application

```bash
streamlit run streamlit_app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 11. Limitations

- The quantum circuit runs on Qiskit AerSimulator rather than a physical quantum processor.
- Simulator measurements do not demonstrate the physical entropy characteristics of actual quantum hardware.
- The classical generator uses Python's pseudorandom number generation.
- A Chi-square goodness-of-fit test examines frequency distribution, not all properties of randomness.
- A single experiment cannot establish the overall superiority of one generator over another.
- The project is an educational demonstration and is not intended for cryptographic applications.

## 12. Future Scope

- Execute the circuit on real quantum hardware.
- Compare results across multiple experiments and larger measurement counts.
- Study statistical properties such as independence and autocorrelation.
- Explore additional quantum gates and multi-qubit circuits.
- Investigate quantum entropy and randomness testing methods.
- Extend the dashboard with experiment history and additional visualizations.

## 13. Conclusion

This project demonstrates the basic principles of quantum random number generation through a single-qubit quantum circuit using Qiskit.

By applying the Hadamard gate and measuring the qubit, the project produces binary outcomes that can be compared with classical pseudorandom values.

The statistical analysis and interactive dashboard help visualize and understand the observed distributions.

Overall, the project provided practical experience with quantum computing fundamentals, Python programming, statistical analysis, data visualization, and application deployment.

## 14. Acknowledgements and References

- [Qiskit Documentation](https://docs.quantum.ibm.com/)
- [Qiskit Aer Documentation](https://qiskit.github.io/qiskit-aer/)
- [Python Documentation](https://docs.python.org/3/)
- [SciPy Documentation](https://docs.scipy.org/doc/scipy/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)

**AI Assistance Acknowledgement:** AI tools were used to assist with learning, code explanations, debugging, and documentation preparation. The project implementation, testing, and understanding of the concepts were carried out as part of the internship work.

---

**Project Level:** Beginner

**Project Domain:** Quantum Computing

**Developed using:** Python and Qiskit