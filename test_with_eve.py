#!/usr/bin/env python3
"""
Test BB84 with Eavesdropper
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.core.alice import Alice
from src.core.bob import Bob
from src.core.quantum_channel import QuantumChannel

class Eve:
    """Simple eavesdropper that intercepts and resends qubits."""
    
    def __init__(self, name="Eve"):
        self.name = name
        
    def intercept(self, qubits):
        """Eve intercepts and measures qubits."""
        import numpy as np
        measured_bits = []
        measured_bases = []
        
        for qubit in qubits:
            # Eve randomly chooses basis
            basis = np.random.choice(['+', 'x'])
            measured_bases.append(basis)
            
            # Measure in chosen basis
            if basis == '+':
                if '|0⟩' in qubit or '|0>' in qubit:
                    measured_bits.append(0)
                elif '|1⟩' in qubit or '|1>' in qubit:
                    measured_bits.append(1)
                else:
                    measured_bits.append(np.random.randint(0, 2))
            else:  # basis == 'x'
                if '|+⟩' in qubit or '|+>' in qubit:
                    measured_bits.append(0)
                elif '|-⟩' in qubit or '|->' in qubit:
                    measured_bits.append(1)
                else:
                    measured_bits.append(np.random.randint(0, 2))
        
        return measured_bits, measured_bases
    
    def resend(self, bits, bases):
        """Resend qubits based on Eve's measurements."""
        resent_qubits = []
        for bit, basis in zip(bits, bases):
            if basis == '+':
                resent_qubits.append('|0>' if bit == 0 else '|1>')
            else:
                resent_qubits.append('|+>' if bit == 0 else '|->')
        return resent_qubits

def test_with_eavesdropper(n_bits=30):
    print("\n" + "="*60)
    print("Testing BB84 with Eavesdropper (Eve)")
    print("="*60)
    
    # Initialize
    alice = Alice()
    bob = Bob()
    channel = QuantumChannel()
    eve = Eve()
    
    # Alice's operations
    print("\n1. Alice generates bits and bases...")
    bits = alice.generate_random_bits(n_bits)
    bases_a = alice.generate_random_bases(n_bits)
    qubits = alice.prepare_qubits(bits, bases_a)
    
    # Eve intercepts
    print("\n2. Eve intercepts the transmission...")
    eve_bits, eve_bases = eve.intercept(qubits)
    resent_qubits = eve.resend(eve_bits, eve_bases)
    
    # Bob receives (thinking it's from Alice)
    print("\n3. Bob receives and measures...")
    bases_b = bob.generate_random_bases(n_bits)
    measurements = bob.measure_qubits(resent_qubits, bases_b)
    
    # Sifting
    print("\n4. Performing sifting...")
    sifted_a = []
    sifted_b = []
    
    for i in range(n_bits):
        if bases_a[i] == bases_b[i]:
            sifted_a.append(bits[i])
            sifted_b.append(measurements[i])
    
    # Calculate error rate
    errors = sum(1 for a, b in zip(sifted_a, sifted_b) if a != b)
    error_rate = errors / len(sifted_a) if sifted_a else 0
    
    print(f"\nResults:")
    print(f"  Total bits: {n_bits}")
    print(f"  Sifted key length: {len(sifted_a)} bits")
    print(f"  Errors in sifted key: {errors}")
    print(f"  Error rate (QBER): {error_rate:.1%}")
    
    # Theoretical expectation: With Eve, QBER should be ~25%
    print(f"\nExpected with Eve: ~25% error rate")
    print(f"Actual: {error_rate:.1%}")
    
    if error_rate > 0.20:
        print("\n🚨 ALERT: High error rate detected! Eve might be present.")
    else:
        print("\n✅ Error rate within normal range.")
    
    return sifted_a, sifted_b, error_rate

if __name__ == "__main__":
    # Run multiple tests to see statistics
    print("Running 5 simulations with Eve...")
    error_rates = []
    
    for i in range(5):
        print(f"\n--- Simulation {i+1} ---")
        sifted_a, sifted_b, qber = test_with_eavesdropper(50)
        error_rates.append(qber)
    
    print("\n" + "="*60)
    print("STATISTICS (with Eve):")
    print("="*60)
    print(f"Average QBER: {sum(error_rates)/len(error_rates):.1%}")
    print(f"Min QBER: {min(error_rates):.1%}")
    print(f"Max QBER: {max(error_rates):.1%}")
    print(f"\nNote: With perfect Eve interception,")
    print("      expected QBER is 25% (theoretical)")
