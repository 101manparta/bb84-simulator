"""
Bob - The receiver in BB84 protocol
"""

import numpy as np

class Bob:
    """Bob receives quantum states and measures them."""
    
    def __init__(self, name="Bob"):
        self.name = name
        self.bases = None
        self.measurements = None
        self.sifted_bits = None
        
    def generate_random_bases(self, n: int) -> list:
        """Generate random measurement bases."""
        self.bases = np.random.choice(['+', 'x'], n).tolist()
        return self.bases
    
    def measure_qubits(self, qubits: list, bases: list) -> list:
        """
        Measure qubits in the chosen bases.
        Returns measured bits (0 or 1).
        """
        measurements = []
        
        for qubit, basis in zip(qubits, bases):
            # Determine if basis matches
            if basis == '+':
                # Measuring in rectilinear basis
                if '|0⟩' in qubit:
                    measurements.append(0)  # |0⟩ → 0
                elif '|1⟩' in qubit:
                    measurements.append(1)  # |1⟩ → 1
                elif '|+⟩' in qubit:
                    # Wrong basis - random result
                    measurements.append(np.random.randint(0, 2))
                elif '|-⟩' in qubit:
                    # Wrong basis - random result
                    measurements.append(np.random.randint(0, 2))
            else:  # basis == 'x'
                # Measuring in diagonal basis
                if '|+⟩' in qubit:
                    measurements.append(0)  # |+⟩ → 0
                elif '|-⟩' in qubit:
                    measurements.append(1)  # |-⟩ → 1
                elif '|0⟩' in qubit:
                    # Wrong basis - random result
                    measurements.append(np.random.randint(0, 2))
                elif '|1⟩' in qubit:
                    # Wrong basis - random result
                    measurements.append(np.random.randint(0, 2))
                    
        self.measurements = measurements
        return measurements
    
    def sift_keys(self, alice_bits: list, alice_bases: list, bob_bases: list) -> tuple:
        """Perform sifting to get matching basis measurements."""
        sifted_alice_bits = []
        sifted_bob_bits = []
        
        # Pastikan measurements sudah ada dan panjangnya sesuai
        if self.measurements is None or len(self.measurements) != len(alice_bits):
            raise ValueError("Bob hasn't measured qubits yet or measurement count doesn't match")
        
        for i, (a_basis, b_basis) in enumerate(zip(alice_bases, bob_bases)):
            if a_basis == b_basis:
                sifted_alice_bits.append(alice_bits[i])
                sifted_bob_bits.append(self.measurements[i])
                
        self.sifted_bits = sifted_bob_bits
        return sifted_alice_bits, sifted_bob_bits
    
    def get_info(self) -> dict:
        """Return Bob's information."""
        return {
            'name': self.name,
            'bases': self.bases[:10] if self.bases else None,
            'measurements': self.measurements[:10] if self.measurements else None,
            'sifted_bits': self.sifted_bits[:10] if self.sifted_bits else None
        }
