#!/usr/bin/env python3
"""
Simple test script for BB84 - Fixed version
"""

import sys
import os

# Add the parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.core.alice import Alice
    from src.core.bob import Bob
    from src.core.quantum_channel import QuantumChannel
    print("✅ Modules imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Current Python path:")
    for p in sys.path:
        print(f"  {p}")
    sys.exit(1)

def test_basic_bb84():
    print("\n" + "="*50)
    print("Testing Basic BB84 Protocol")
    print("="*50)
    
    # Initialize
    alice = Alice()
    bob = Bob()
    channel = QuantumChannel()
    
    # Step 1: Alice generates 10 random bits
    print("\n1. Alice generates random bits...")
    bits = alice.generate_random_bits(10)
    print(f"   Bits: {bits}")
    
    # Step 2: Alice chooses random bases
    print("\n2. Alice chooses random bases...")
    bases_alice = alice.generate_random_bases(10)
    print(f"   Bases: {bases_alice}")
    
    # Step 3: Alice prepares qubits
    print("\n3. Alice prepares qubits...")
    qubits = alice.prepare_qubits(bits, bases_alice)
    print(f"   Qubits: {qubits}")
    
    # Step 4: Send through channel
    print("\n4. Sending through quantum channel...")
    received = channel.send(qubits)
    print(f"   Received: {received}")
    
    # Step 5: Bob chooses random bases
    print("\n5. Bob chooses random bases...")
    bases_bob = bob.generate_random_bases(10)
    print(f"   Bob's bases: {bases_bob}")
    
    # Step 6: Bob measures
    print("\n6. Bob measures qubits...")
    measurements = bob.measure_qubits(received, bases_bob)
    print(f"   Measurements: {measurements}")
    
    # Step 7: Sifting
    print("\n7. Performing sifting (comparing bases)...")
    print(f"   Alice bases: {bases_alice}")
    print(f"   Bob bases:   {bases_bob}")
    
    # Find matching bases
    matching_indices = []
    for i in range(len(bases_alice)):
        if bases_alice[i] == bases_bob[i]:
            matching_indices.append(i)
    
    print(f"\n   Matching bases at indices: {matching_indices}")
    
    # Get sifted keys
    sifted_alice = [bits[i] for i in matching_indices]
    sifted_bob = [measurements[i] for i in matching_indices]
    
    print(f"\n   Sifted Alice bits: {sifted_alice}")
    print(f"   Sifted Bob bits:   {sifted_bob}")
    
    # Check if they match
    if sifted_alice == sifted_bob:
        print("\n✅ SUCCESS: Sifted keys match perfectly!")
    else:
        mismatches = sum(1 for a, b in zip(sifted_alice, sifted_bob) if a != b)
        print(f"\n⚠️  Keys have {mismatches} mismatches")
    
    return sifted_alice, sifted_bob

if __name__ == "__main__":
    test_basic_bb84()
