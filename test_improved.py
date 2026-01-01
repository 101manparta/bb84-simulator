#!/usr/bin/env python3
"""
Improved BB84 test with correct Eve implementation
"""

import numpy as np

def simulate_bb84_correct(n_bits=1000, with_eve=False):
    """
    Correct implementation of BB84 with proper quantum mechanics.
    
    Key points:
    1. When Eve measures in wrong basis, she gets random result
    2. When she resends in her basis, Bob gets random if his basis different
    3. This causes 25% error rate when Eve intercepts everything
    """
    
    # Alice generates random bits and bases
    alice_bits = np.random.randint(0, 2, n_bits)
    alice_bases = np.random.choice(['+', 'x'], n_bits)
    
    # Prepare qubits (quantum states)
    # We'll represent states as tuples: (basis, bit)
    qubits = []
    for bit, basis in zip(alice_bits, alice_bases):
        qubits.append((basis, bit))  # (basis used, bit value)
    
    # Eve's interception
    if with_eve:
        eve_bases = np.random.choice(['+', 'x'], n_bits)
        eve_measurements = []
        
        for i, (alice_basis, alice_bit) in enumerate(qubits):
            if eve_bases[i] == alice_basis:
                # Eve measures correctly
                eve_measurements.append(alice_bit)
            else:
                # Wrong basis - random result (50/50)
                eve_measurements.append(np.random.randint(0, 2))
        
        # Eve resends in her basis
        qubits = [(eve_bases[i], eve_measurements[i]) for i in range(n_bits)]
    
    # Bob measures
    bob_bases = np.random.choice(['+', 'x'], n_bits)
    bob_measurements = []
    
    for i, (state_basis, state_bit) in enumerate(qubits):
        if bob_bases[i] == state_basis:
            # Correct basis measurement
            bob_measurements.append(state_bit)
        else:
            # Wrong basis - random result
            bob_measurements.append(np.random.randint(0, 2))
    
    # Sifting: keep only when Alice and Bob used same basis
    sifted_alice = []
    sifted_bob = []
    
    for i in range(n_bits):
        if alice_bases[i] == bob_bases[i]:
            sifted_alice.append(alice_bits[i])
            sifted_bob.append(bob_measurements[i])
    
    # Calculate statistics
    if sifted_alice:
        errors = sum(1 for a, b in zip(sifted_alice, sifted_bob) if a != b)
        qber = errors / len(sifted_alice)
        
        # Calculate Eve's information
        if with_eve:
            # Eve's success when she used correct basis
            eve_correct = 0
            eve_total_correct_basis = 0
            
            for i in range(n_bits):
                if eve_bases[i] == alice_bases[i]:
                    eve_total_correct_basis += 1
                    if eve_measurements[i] == alice_bits[i]:
                        eve_correct += 1
            
            eve_success = eve_correct / eve_total_correct_basis if eve_total_correct_basis > 0 else 0
            
            # Eve's information about sifted key
            eve_sifted_correct = 0
            for i in range(n_bits):
                if alice_bases[i] == bob_bases[i]:  # This bit is in sifted key
                    if eve_bases[i] == alice_bases[i] and eve_measurements[i] == alice_bits[i]:
                        eve_sifted_correct += 1
            
            eve_sifted_info = eve_sifted_correct / len(sifted_alice) if sifted_alice else 0
            
            return {
                'qber': qber,
                'eve_success': eve_success,
                'eve_sifted_info': eve_sifted_info,
                'key_length': len(sifted_alice),
                'errors': errors
            }
        else:
            return {
                'qber': qber,
                'key_length': len(sifted_alice),
                'errors': errors
            }
    
    return None

def run_comprehensive_test():
    """Run comprehensive test with proper statistics."""
    print("="*70)
    print("COMPREHENSIVE BB84 TEST WITH CORRECT IMPLEMENTATION")
    print("="*70)
    
    # Test parameters
    n_bits_list = [10, 100, 1000, 10000]
    n_simulations = 5
    
    for n_bits in n_bits_list:
        print(f"\n{'='*60}")
        print(f"Testing with {n_bits} bits per simulation")
        print(f"{'='*60}")
        
        results_no_eve = []
        results_with_eve = []
        
        for sim in range(n_simulations):
            # Without Eve
            res1 = simulate_bb84_correct(n_bits, with_eve=False)
            if res1:
                results_no_eve.append(res1)
            
            # With Eve
            res2 = simulate_bb84_correct(n_bits, with_eve=True)
            if res2:
                results_with_eve.append(res2)
        
        # Calculate statistics
        if results_no_eve:
            avg_qber_no_eve = np.mean([r['qber'] for r in results_no_eve])
            avg_keylen_no_eve = np.mean([r['key_length'] for r in results_no_eve])
            
            print(f"\nNO EVE (averaged over {len(results_no_eve)} simulations):")
            print(f"  Average QBER: {avg_qber_no_eve:.4%} (expected: 0%)")
            print(f"  Average key length: {avg_keylen_no_eve:.1f} bits")
            print(f"  Key rate: {avg_keylen_no_eve/n_bits:.1%} (expected: ~50%)")
        
        if results_with_eve:
            avg_qber_eve = np.mean([r['qber'] for r in results_with_eve])
            avg_eve_success = np.mean([r['eve_success'] for r in results_with_eve])
            avg_eve_sifted = np.mean([r['eve_sifted_info'] for r in results_with_eve])
            avg_keylen_eve = np.mean([r['key_length'] for r in results_with_eve])
            
            print(f"\nWITH EVE (averaged over {len(results_with_eve)} simulations):")
            print(f"  Average QBER: {avg_qber_eve:.4%} (expected: 25%)")
            print(f"  Eve's success (correct basis): {avg_eve_success:.1%} (expected: 100%)")
            print(f"  Eve's info about sifted key: {avg_eve_sifted:.1%} (expected: 50%)")
            print(f"  Average key length: {avg_keylen_eve:.1f} bits")
            print(f"  Key rate: {avg_keylen_eve/n_bits:.1%}")
            
            # Check if results match theory
            qber_error = abs(avg_qber_eve - 0.25)
            if qber_error < 0.02:  # Within 2%
                print(f"  ✅ QBER matches theory (error: {qber_error:.3%})")
            else:
                print(f"  ⚠️  QBER differs from theory (error: {qber_error:.3%})")

def explain_theory():
    """Explain the theoretical expectations."""
    print("\n" + "="*70)
    print("THEORETICAL EXPLANATION")
    print("="*70)
    
    print("\nWhy QBER should be 25% when Eve intercepts:")
    print("1. Alice sends bit in random basis (+ or x)")
    print("2. Eve measures in random basis:")
    print("   - 50% chance: Correct basis → measures correctly")
    print("   - 50% chance: Wrong basis → random result (50/50)")
    print("3. Eve resends in her basis")
    print("4. Bob measures in random basis:")
    print("   - If Bob's basis = Eve's basis: gets Eve's bit")
    print("   - If different: random result")
    
    print("\nProbability calculation for sifted key (Alice basis = Bob basis):")
    print("Case 1: Eve had correct basis (50%):")
    print("  - Eve measures correctly (100%)")
    print("  - Bob gets correct bit (100%)")
    print("  → Error: 0%")
    
    print("\nCase 2: Eve had wrong basis (50%):")
    print("  - Eve gets random bit (50% correct)")
    print("  - Bob gets random if his basis ≠ Eve's (50% of time)")
    print("  → Overall error in this case: 50%")
    
    print("\nTotal QBER = (0.5 × 0%) + (0.5 × 50%) = 25%")
    
    print("\nEve's information about sifted key:")
    print("Eve knows bit if: her basis = Alice basis (50%)")
    print("But only half of bits become sifted key")
    print("→ Eve knows 50% of sifted key bits")

def interactive_demo():
    """Interactive demonstration."""
    print("\n" + "="*70)
    print("BB84 INTERACTIVE DEMONSTRATION")
    print("="*70)
    
    while True:
        print("\nOptions:")
        print("1. Run simulation with current parameters")
        print("2. Change number of bits")
        print("3. Show theoretical explanation")
        print("4. Run comprehensive test")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            n_bits = 1000
            with_eve = input("Include Eve? (y/n): ").lower() == 'y'
            
            print(f"\nRunning simulation with {n_bits} bits, Eve={'YES' if with_eve else 'NO'}...")
            result = simulate_bb84_correct(n_bits, with_eve)
            
            if result:
                print(f"\nResults:")
                print(f"  Sifted key length: {result['key_length']} bits")
                print(f"  QBER: {result['qber']:.4%}")
                
                if with_eve:
                    print(f"  Eve's success rate: {result['eve_success']:.1%}")
                    print(f"  Eve's info about sifted key: {result['eve_sifted_info']:.1%}")
                    
                    if abs(result['qber'] - 0.25) < 0.05:
                        print(f"\n  ✅ QBER close to theoretical 25%")
                    else:
                        print(f"\n  ⚠️  QBER differs from expected 25%")
        
        elif choice == "2":
            n_bits = int(input("Enter number of bits: ") or 1000)
            print(f"Set to {n_bits} bits")
        
        elif choice == "3":
            explain_theory()
        
        elif choice == "4":
            run_comprehensive_test()
        
        elif choice == "5":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice")

if __name__ == "__main__":
    # First, show theoretical explanation
    explain_theory()
    
    # Then run interactive demo
    interactive_demo()
