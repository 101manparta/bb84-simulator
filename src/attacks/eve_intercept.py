"""
Eve - The eavesdropper in BB84 protocol
"""

import numpy as np

class Eve:
    """Eve tries to intercept and measure qubits without being detected."""
    
    def __init__(self, name="Eve"):
        self.name = name
        self.intercepted_bits = []
        self.intercepted_bases = []
        self.resent_qubits = []
        self.success_count = 0
        self.total_interceptions = 0
        
    def intercept(self, qubits: list) -> tuple:
        """
        Intercept qubits from the channel.
        Eve randomly chooses bases to measure in.
        """
        intercepted_bits = []
        intercepted_bases = []
        
        for qubit in qubits:
            # Eve randomly chooses a basis
            eve_basis = np.random.choice(['+', 'x'])
            self.intercepted_bases.append(eve_basis)
            
            # Measure the qubit
            if eve_basis == '+':
                if '|0⟩' in qubit:
                    intercepted_bits.append(0)
                elif '|1⟩' in qubit:
                    intercepted_bits.append(1)
                else:
                    # Wrong basis - random guess
                    intercepted_bits.append(np.random.randint(0, 2))
            else:  # eve_basis == 'x'
                if '|+⟩' in qubit:
                    intercepted_bits.append(0)
                elif '|-⟩' in qubit:
                    intercepted_bits.append(1)
                else:
                    # Wrong basis - random guess
                    intercepted_bits.append(np.random.randint(0, 2))
            
            self.total_interceptions += 1
            
        self.intercepted_bits = intercepted_bits
        return intercepted_bits, intercepted_bases
    
    def resend(self, bits: list, bases: list) -> list:
        """
        Resend qubits to Bob based on Eve's measurements.
        This is how Eve tries to hide her presence.
        """
        resent_qubits = []
        
        for bit, basis in zip(bits, bases):
            if basis == '+':
                resent_qubits.append('|0⟩' if bit == 0 else '|1⟩')
            else:
                resent_qubits.append('|+⟩' if bit == 0 else '|-⟩')
                
        self.resent_qubits = resent_qubits
        return resent_qubits
    
    def calculate_success_rate(self, alice_bits: list, alice_bases: list) -> float:
        """
        Calculate how many bits Eve correctly intercepted.
        Only counts when Eve used the correct basis.
        """
        if not self.intercepted_bits or len(self.intercepted_bits) != len(alice_bits):
            return 0.0
            
        correct = 0
        total_with_correct_basis = 0
        
        for i in range(len(alice_bits)):
            if self.intercepted_bases[i] == alice_bases[i]:
                total_with_correct_basis += 1
                if self.intercepted_bits[i] == alice_bits[i]:
                    correct += 1
                    self.success_count += 1
                    
        if total_with_correct_basis == 0:
            return 0.0
            
        return correct / total_with_correct_basis
    
    def get_info(self) -> dict:
        """Return Eve's information."""
        return {
            'name': self.name,
            'intercepted_bits': self.intercepted_bits[:10] if self.intercepted_bits else None,
            'intercepted_bases': self.intercepted_bases[:10] if self.intercepted_bases else None,
            'success_rate': self.calculate_success_rate([], []) if self.total_interceptions > 0 else 0.0
        }
