"""
Alice - The sender in BB84 protocol
"""

import numpy as np

class Alice:
    """Alice generates random bits and encodes them as quantum states."""
    
    def __init__(self, name="Alice"):
        self.name = name
        self.bits = None
        self.bases = None
        self.qubits = None
        
    def generate_random_bits(self, n: int) -> list:
        """Generate n random bits (0 or 1)."""
        self.bits = np.random.randint(0, 2, n).tolist()
        return self.bits
    
    def generate_random_bases(self, n: int) -> list:
        """Generate random bases: '+' for rectilinear, 'x' for diagonal."""
        self.bases = np.random.choice(['+', 'x'], n).tolist()
        return self.bases
    
    def prepare_qubits(self, bits: list, bases: list) -> list:
        """
        Prepare qubits based on bits and bases.
        
        Quantum states representation:
        - |0⟩ or |+⟩ for bit 0 in + basis
        - |1⟩ or |-⟩ for bit 1 in + basis  
        - |+⟩ or |↗⟩ for bit 0 in x basis
        - |-⟩ or |↘⟩ for bit 1 in x basis
        """
        states = []
        for bit, basis in zip(bits, bases):
            if basis == '+':  # Rectilinear basis (vertical/horizontal)
                states.append('|0⟩' if bit == 0 else '|1⟩')
            else:  # Diagonal basis (45°/135°)
                states.append('|+⟩' if bit == 0 else '|-⟩')
        self.qubits = states
        return states
    
    def get_info(self) -> dict:
        """Return Alice's information."""
        return {
            'name': self.name,
            'bits': self.bits[:10] if self.bits else None,
            'bases': self.bases[:10] if self.bases else None,
            'qubits': self.qubits[:10] if self.qubits else None
        }
