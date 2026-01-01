#!/usr/bin/env python3
"""
Test BB84 with Eavesdropper - FIXED VERSION
"""

import sys
import os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.core.alice import Alice
from src.core.bob import Bob
from src.core.quantum_channel import QuantumChannel

class SimpleEve:
    """Simple eavesdropper that intercepts and resends qubits."""
    
    def __init__(self, name="Eve"):
        self.name = name
        
    def intercept_and_resend(self, qubits):
        """Eve intercepts, measures, and resends qubits."""
        measured_bits = []
        measured_bases = []
        resent_qubits = []
        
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
                    # Wrong basis - random guess
                    measured_bits.append(np.random.randint(0, 2))
            else:  # basis == 'x'
                if '|+⟩' in qubit or '|+>' in qubit:
                    measured_bits.append(0)
                elif '|-⟩' in qubit or '|->' in qubit:
                    measured_bits.append(1)
                else:
                    # Wrong basis - random guess
                    measured_bits.append(np.random.randint(0, 2))
            
            # Resend based on measurement
            if basis == '+':
                resent_qubits.append('|0>' if measured_bits[-1] == 0 else '|1>')
            else:
                resent_qubits.append('|+>' if measured_bits[-1] == 0 else '|->')
        
        return measured_bits, measured_bases, resent_qubits

def simulate_bb84_with_eve(n_bits=30):
    """Simulate BB84 protocol with eavesdropper."""
    print(f"\nSimulating BB84 with {n_bits} bits and Eve...")
    print("-" * 50)
    
    # Initialize
    alice = Alice()
    bob = Bob()
    eve = SimpleEve()
    
    # 1. Alice generates random bits and bases
    alice_bits = alice.generate_random_bits(n_bits)
    alice_bases = alice.generate_random_bases(n_bits)
    
    # 2. Alice prepares qubits
    qubits = alice.prepare_qubits(alice_bits, alice_bases)
    
    # 3. Eve intercepts and resends
    print("Eve intercepting transmission...")
    eve_bits, eve_bases, eve_qubits = eve.intercept_and_resend(qubits)
    
    # 4. Bob measures
    bob_bases = bob.generate_random_bases(n_bits)
    bob_measurements = []
    
    for qubit, basis in zip(eve_qubits, bob_bases):
        if basis == '+':
            if '|0>' in qubit:
                bob_measurements.append(0)
            elif '|1>' in qubit:
                bob_measurements.append(1)
            else:
                bob_measurements.append(np.random.randint(0, 2))
        else:  # basis == 'x'
            if '|+>' in qubit:
                bob_measurements.append(0)
            elif '|->' in qubit:
                bob_measurements.append(1)
            else:
                bob_measurements.append(np.random.randint(0, 2))
    
    # 5. Sifting - only keep bits where Alice and Bob used same basis
    sifted_alice = []
    sifted_bob = []
    
    for i in range(n_bits):
        if alice_bases[i] == bob_bases[i]:
            sifted_alice.append(alice_bits[i])
            # Pastikan index valid untuk bob_measurements
            if i < len(bob_measurements):
                sifted_bob.append(bob_measurements[i])
            else:
                # Fallback jika ada masalah index
                sifted_bob.append(np.random.randint(0, 2))
    
    # 6. Calculate results
    if sifted_alice and sifted_bob and len(sifted_alice) == len(sifted_bob):
        errors = sum(1 for a, b in zip(sifted_alice, sifted_bob) if a != b)
        qber = errors / len(sifted_alice)
        
        print(f"\nResults:")
        print(f"  Total bits transmitted: {n_bits}")
        print(f"  Sifted key length: {len(sifted_alice)} bits")
        print(f"  Errors in sifted key: {errors}")
        print(f"  Quantum Bit Error Rate (QBER): {qber:.2%}")
        
        # Calculate Eve's success rate (when she used correct basis)
        eve_correct = 0
        eve_total_correct_basis = 0
        
        for i in range(n_bits):
            if eve_bases[i] == alice_bases[i]:
                eve_total_correct_basis += 1
                if eve_bits[i] == alice_bits[i]:
                    eve_correct += 1
        
        eve_success = eve_correct / eve_total_correct_basis if eve_total_correct_basis > 0 else 0
        print(f"  Eve's success rate (correct basis): {eve_success:.2%}")
        
        return {
            'sifted_key_length': len(sifted_alice),
            'qber': qber,
            'eve_success': eve_success,
            'sifted_alice': sifted_alice,
            'sifted_bob': sifted_bob
        }
    else:
        print("Error: Could not generate sifted keys")
        return None

def run_multiple_simulations(n_simulations=10, n_bits=50):
    """Run multiple simulations to collect statistics."""
    print("=" * 60)
    print(f"Running {n_simulations} BB84 simulations with Eve")
    print(f"Each simulation with {n_bits} bits")
    print("=" * 60)
    
    results = []
    
    for i in range(n_simulations):
        print(f"\n--- Simulation {i+1}/{n_simulations} ---")
        result = simulate_bb84_with_eve(n_bits)
        if result:
            results.append(result)
    
    # Calculate statistics
    if results:
        print("\n" + "=" * 60)
        print("FINAL STATISTICS")
        print("=" * 60)
        
        avg_qber = np.mean([r['qber'] for r in results])
        avg_eve_success = np.mean([r['eve_success'] for r in results])
        avg_key_length = np.mean([r['sifted_key_length'] for r in results])
        
        print(f"\nAverage results over {len(results)} simulations:")
        print(f"  Average QBER: {avg_qber:.2%}")
        print(f"  Average Eve success rate: {avg_eve_success:.2%}")
        print(f"  Average sifted key length: {avg_key_length:.1f} bits")
        print(f"  Average key rate: {avg_key_length/n_bits:.1%}")
        
        print(f"\nTheoretical expectations:")
        print(f"  Expected QBER with Eve: 25%")
        print(f"  Expected Eve success (correct basis): 50%")
        print(f"  Expected sifted key rate: ~50%")
        
        print(f"\nConclusion:")
        if abs(avg_qber - 0.25) < 0.05:
            print("  ✅ QBER close to theoretical 25% - Eve detected!")
        else:
            print("  ⚠️  QBER differs from expected - check implementation")
    
    return results

def interactive_test():
    """Interactive test mode."""
    print("🔐 BB84 with Eavesdropper - Interactive Test")
    print("-" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Single simulation")
        print("2. Run multiple simulations")
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            n_bits = int(input("Number of bits (default 30): ") or 30)
            simulate_bb84_with_eve(n_bits)
            
        elif choice == "2":
            n_sim = int(input("Number of simulations (default 10): ") or 10)
            n_bits = int(input("Bits per simulation (default 50): ") or 50)
            run_multiple_simulations(n_sim, n_bits)
            
        elif choice == "3":
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    # Uncomment salah satu:
    # run_multiple_simulations(5, 30)  # 5 simulations, 30 bits each
    interactive_test()  # Mode interaktif
