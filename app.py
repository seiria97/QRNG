
import math

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


# ==========================================
# QUANTUM RANDOM NUMBER GENERATOR
# ==========================================

def generate_numbers(number_count, minimum, maximum):

    # Calculate the number of possible values
    range_size = maximum - minimum + 1

    # Calculate how many qubits are required
    num_qubits = max(1, math.ceil(math.log2(range_size)))

    # Create quantum circuit
    circuit = QuantumCircuit(num_qubits, num_qubits)

    # Apply Hadamard gate to every qubit
    for qubit in range(num_qubits):
        circuit.h(qubit)

    # Measure all qubits
    circuit.measure(
        range(num_qubits),
        range(num_qubits)
    )

    # Create quantum simulator
    simulator = AerSimulator()

    # Compile the circuit
    compiled = transpile(circuit, simulator)

    # Store generated numbers
    generated = []

    # Generate until the required quantity is reached
    while len(generated) < number_count:

        remaining = number_count - len(generated)

        # Execute the quantum circuit
        result = simulator.run(
            compiled,
            shots=remaining * 10
        ).result()

        # Retrieve measurement outcomes
        counts = result.get_counts()

        # Process every binary outcome
        for binary, count in counts.items():

            # Convert binary into decimal
            decimal = int(binary, 2)

            # Accept only values within the selected range
            if decimal < range_size:

                # Store individual measurement outcomes
                for _ in range(count):

                    if len(generated) < number_count:

                        generated.append({
                            "binary": binary,
                            "decimal": decimal,
                            "number": decimal + minimum
                        })

    return generated, circuit, num_qubits


# ==========================================
# MAIN PROGRAM
# ==========================================

print("\n========================================")
print("     QUANTUM RANDOM NUMBER GENERATOR")
print("========================================")

print("\nGenerate random numbers using quantum")
print("superposition and measurement.\n")


# Get user inputs
number_count = int(input("How many numbers do you want? "))

minimum = int(input("Enter minimum number: "))

maximum = int(input("Enter maximum number: "))


# ==========================================
# INPUT VALIDATION
# ==========================================

if number_count < 1 or number_count > 100:

    print("\nPlease enter a quantity between 1 and 100.")

elif maximum < minimum:

    print("\nMaximum must be greater than or equal to minimum.")

elif maximum - minimum + 1 > 65536:

    print("\nPlease select a smaller range.")

else:

    print("\nGenerating quantum random numbers...\n")

    # Generate numbers
    results, circuit, qubits = generate_numbers(
        number_count,
        minimum,
        maximum
    )


    # ======================================
    # DISPLAY GENERATED NUMBERS
    # ======================================

    print("========== GENERATED RESULTS ==========\n")

    for index, item in enumerate(results, start=1):

        print(f"Number {index}: {item['number']}")
        print(f"Binary: {item['binary']}")
        print(f"Decimal: {item['decimal']}")
        print("--------------------------------------")


    # ======================================
    # STATISTICS
    # ======================================

    zero_count = sum(
        item["binary"].count("0") for item in results
    )

    one_count = sum(
        item["binary"].count("1") for item in results
    )

    print("\n========== STATISTICS ==========")

    print("Numbers generated:", len(results))
    print("Total zeros:", zero_count)
    print("Total ones:", one_count)


    # ======================================
    # FREQUENCY DISTRIBUTION
    # ======================================

    print("\n========== FREQUENCY DISTRIBUTION ==========")

    numbers = [item["number"] for item in results]

    for number in sorted(set(numbers)):

        print(f"{number}: {numbers.count(number)} times")


    # ======================================
    # QUANTUM CIRCUIT
    # ======================================

    print("\n========== QUANTUM CIRCUIT ==========")

    print("Number of qubits:", qubits)

    print(circuit.draw(output="text"))


    # ======================================
    # PROJECT EXPLANATION
    # ======================================

    print("\n========== HOW IT WORKS ==========")

    print("1. Create quantum bits using Qiskit.")
    print("2. Apply Hadamard gates to create superposition.")
    print("3. Measure the qubits to obtain binary outcomes.")
    print("4. Convert binary sequences into decimal numbers.")
    print("5. Select valid numbers within the requested range.")

    print("\nNote: This application uses Qiskit Aer simulation.")
    print("It does not use a physical quantum computer.")

    print("\nThank you for using QRNG!")
