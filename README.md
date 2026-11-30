# Quantum Random Number Generator (QRNG)

A Python-based Quantum Random Number Generator built using Qiskit and Qiskit Aer Simulator.

## About the Project

This project generates random numbers using quantum superposition and measurement.

Hadamard gates are applied to qubits to create superposition. The quantum circuit is then measured to produce binary outcomes, which are converted into decimal numbers within a user-defined range.

## Features

- Generates quantum measurement-based random numbers.
- Allows users to select the number of outputs.
- Supports custom minimum and maximum values.
- Converts binary outcomes into decimal numbers.
- Displays frequency distribution and statistics.
- Shows the quantum circuit.

## Technologies Used

- Python
- Qiskit
- Qiskit Aer

## Installation

Install the required libraries:

```bash
pip install qiskit qiskit-aer
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/seiria97/QRNG.git
```

Navigate into the project folder:

```bash
cd quantum-random-number-generator
```

Run the program:

```bash
python app.py
```

## How It Works

1. Creates a quantum circuit.
2. Applies Hadamard gates to create superposition.
3. Measures the qubits to obtain binary outcomes.
4. Converts binary outcomes into decimal values.
5. Uses rejection sampling to obtain numbers within the selected range.

## Note

This project currently uses the Qiskit Aer quantum simulator and does not execute on physical quantum hardware.
