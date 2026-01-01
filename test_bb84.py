from src.core.alice import Alice
from src.core.bob import Bob
from src.core.quantum_channel import QuantumChannel

# Setup
alice = Alice()
bob = Bob()
channel = QuantumChannel()

# Generate 10 bits
bits = alice.generate_random_bits(10)
bases_alice = alice.generate_random_bases(10)

print("Alice's bits:", bits)
print("Alice's bases:", bases_alice)

# Prepare and send qubits
qubits = alice.prepare_qubits(bits, bases_alice)
print("Qubits:", qubits)

# Bob measures
bases_bob = bob.generate_random_bases(10)
measurements = bob.measure_qubits(qubits, bases_bob)

print("Bob's bases:", bases_bob)
print("Bob's measurements:", measurements)

# Sift keys
sifted_alice, sifted_bob = bob.sift_keys(bits, bases_alice, bases_bob)
print("\nSifted Alice bits:", sifted_alice)
print("Sifted Bob bits:  ", sifted_bob)
print("Match:", sifted_alice == sifted_bob)
