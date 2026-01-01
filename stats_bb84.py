#!/usr/bin/env python3
"""
BB84 Statistics and Visualization
Statistical analysis of BB84 protocol performance
"""

import numpy as np
import matplotlib.pyplot as plt
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def simulate_bb84_simple(n_bits, with_eve=False):
    """Simple BB84 simulation for statistical analysis."""
    # Alice
    alice_bits = np.random.randint(0, 2, n_bits)
    alice_bases = np.random.choice(['+', 'x'], n_bits)
    
    # Prepare qubits
    qubits = []
    for bit, basis in zip(alice_bits, alice_bases):
        if basis == '+':
            qubits.append('|0>' if bit == 0 else '|1>')
        else:
            qubits.append('|+>' if bit == 0 else '|->')
    
    # Eve interception
    if with_eve:
        eve_bases = np.random.choice(['+', 'x'], n_bits)
        eve_qubits = []
        for i, qubit in enumerate(qubits):
            if eve_bases[i] == '+':
                if '|0>' in qubit:
                    eve_qubits.append('|0>')
                elif '|1>' in qubit:
                    eve_qubits.append('|1>')
                else:
                    eve_qubits.append('|0>' if np.random.random() < 0.5 else '|1>')
            else:
                if '|+>' in qubit:
                    eve_qubits.append('|+>')
                elif '|->' in qubit:
                    eve_qubits.append('|->')
                else:
                    eve_qubits.append('|+>' if np.random.random() < 0.5 else '|->')
        qubits = eve_qubits
    
    # Bob
    bob_bases = np.random.choice(['+', 'x'], n_bits)
    bob_bits = []
    for qubit, basis in zip(qubits, bob_bases):
        if basis == '+':
            if '|0>' in qubit:
                bob_bits.append(0)
            elif '|1>' in qubit:
                bob_bits.append(1)
            else:
                bob_bits.append(np.random.randint(0, 2))
        else:
            if '|+>' in qubit:
                bob_bits.append(0)
            elif '|->' in qubit:
                bob_bits.append(1)
            else:
                bob_bits.append(np.random.randint(0, 2))
    
    # Sifting
    sifted_alice = []
    sifted_bob = []
    for i in range(n_bits):
        if alice_bases[i] == bob_bases[i]:
            sifted_alice.append(alice_bits[i])
            sifted_bob.append(bob_bits[i])
    
    # Calculate QBER
    if sifted_alice:
        errors = sum(1 for a, b in zip(sifted_alice, sifted_bob) if a != b)
        qber = errors / len(sifted_alice)
        return {
            'qber': qber,
            'key_length': len(sifted_alice),
            'sifted_rate': len(sifted_alice) / n_bits,
            'errors': errors
        }
    return {'qber': 0, 'key_length': 0, 'sifted_rate': 0, 'errors': 0}

def run_statistical_analysis():
    """Run comprehensive statistical analysis."""
    print("="*70)
    print("BB84 STATISTICAL ANALYSIS")
    print("="*70)
    
    # Parameters
    n_simulations = 200
    n_bits = 100
    
    print(f"\nRunning {n_simulations} simulations with {n_bits} bits each...")
    
    # Collect data
    results_no_eve = []
    results_with_eve = []
    
    for i in range(n_simulations):
        results_no_eve.append(simulate_bb84_simple(n_bits, with_eve=False))
        results_with_eve.append(simulate_bb84_simple(n_bits, with_eve=True))
        
        if (i + 1) % 50 == 0:
            print(f"  Completed {i + 1}/{n_simulations} simulations")
    
    # Extract QBER values
    qber_no_eve = [r['qber'] for r in results_no_eve]
    qber_with_eve = [r['qber'] for r in results_with_eve]
    
    # Create visualization
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Plot 1: QBER Histograms
    ax1 = axes[0, 0]
    bins = np.linspace(0, 0.5, 30)
    ax1.hist(qber_no_eve, bins=bins, alpha=0.7, label='No Eve', color='blue', density=True)
    ax1.hist(qber_with_eve, bins=bins, alpha=0.7, label='With Eve', color='red', density=True)
    ax1.axvline(x=0.25, color='red', linestyle='--', linewidth=2, label='Theoretical (25%)')
    ax1.axvline(x=0.0, color='blue', linestyle='--', linewidth=2, label='Theoretical (0%)')
    ax1.set_xlabel('Quantum Bit Error Rate (QBER)')
    ax1.set_ylabel('Probability Density')
    ax1.set_title('QBER Distribution: With vs Without Eavesdropper')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Box Plot
    ax2 = axes[0, 1]
    box_data = [qber_no_eve, qber_with_eve]
    box_labels = ['No Eve', 'With Eve']
    bp = ax2.boxplot(box_data, labels=box_labels, patch_artist=True)
    
    # Color boxes
    colors = ['lightblue', 'lightcoral']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    
    ax2.set_ylabel('QBER')
    ax2.set_title('QBER Statistics Comparison')
    ax2.grid(True, alpha=0.3)
    
    # Plot 3: Convergence to Theoretical Value
    ax3 = axes[1, 0]
    
    # Calculate running averages
    running_avg_no_eve = np.cumsum(qber_no_eve) / np.arange(1, len(qber_no_eve) + 1)
    running_avg_with_eve = np.cumsum(qber_with_eve) / np.arange(1, len(qber_with_eve) + 1)
    
    ax3.plot(running_avg_no_eve, label='No Eve (running avg)', color='blue', linewidth=2)
    ax3.plot(running_avg_with_eve, label='With Eve (running avg)', color='red', linewidth=2)
    ax3.axhline(y=0.25, color='red', linestyle='--', alpha=0.5, label='25% line')
    ax3.axhline(y=0.0, color='blue', linestyle='--', alpha=0.5, label='0% line')
    ax3.set_xlabel('Number of Simulations')
    ax3.set_ylabel('Average QBER')
    ax3.set_title('Convergence to Theoretical QBER')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Plot 4: Error Probability Distribution
    ax4 = axes[1, 1]
    
    # Theoretical vs actual error rates
    n_trials = 1000
    theoretical_errors = np.random.binomial(n_bits//2, 0.25, n_trials) / (n_bits//2)
    actual_errors = np.array(qber_with_eve[:n_trials])
    
    ax4.hist(theoretical_errors, bins=30, alpha=0.5, label='Theoretical', color='green', density=True)
    ax4.hist(actual_errors, bins=30, alpha=0.5, label='Simulated', color='orange', density=True)
    ax4.set_xlabel('QBER')
    ax4.set_ylabel('Density')
    ax4.set_title('Theoretical vs Simulated Error Distribution')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Add summary text
    plt.figtext(0.1, 0.02, 
                f"Statistical Summary (n={n_simulations} simulations, {n_bits} bits each):\n"
                f"No Eve: μ={np.mean(qber_no_eve):.3%}, σ={np.std(qber_no_eve):.3%}\n"
                f"With Eve: μ={np.mean(qber_with_eve):.3%}, σ={np.std(qber_with_eve):.3%}\n"
                f"Theoretical: 0% (no Eve), 25% (with Eve)",
                fontsize=9, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray"))
    
    plt.show()
    
    # Print summary statistics
    print("\n" + "="*70)
    print("STATISTICAL SUMMARY")
    print("="*70)
    
    print(f"\nWithout Eve:")
    print(f"  Average QBER: {np.mean(qber_no_eve):.4%}")
    print(f"  Standard Deviation: {np.std(qber_no_eve):.4%}")
    print(f"  Minimum QBER: {np.min(qber_no_eve):.4%}")
    print(f"  Maximum QBER: {np.max(qber_no_eve):.4%}")
    
    print(f"\nWith Eve:")
    print(f"  Average QBER: {np.mean(qber_with_eve):.4%}")
    print(f"  Standard Deviation: {np.std(qber_with_eve):.4%}")
    print(f"  Minimum QBER: {np.min(qber_with_eve):.4%}")
    print(f"  Maximum QBER: {np.max(qber_with_eve):.4%}")
    
    print(f"\nTheoretical Values:")
    print(f"  Expected without Eve: 0.0000%")
    print(f"  Expected with Eve: 25.0000%")
    
    # Statistical test
    from scipy import stats
    
    print(f"\nStatistical Test (t-test comparing with Eve to 25%):")
    t_stat, p_value = stats.ttest_1samp(qber_with_eve, 0.25)
    print(f"  t-statistic: {t_stat:.4f}")
    print(f"  p-value: {p_value:.4f}")
    
    if p_value > 0.05:
        print(f"  ✅ Not significantly different from 25% (p > 0.05)")
    else:
        print(f"  ⚠️  Significantly different from 25% (p ≤ 0.05)")
    
    print(f"\nConclusion:")
    print(f"  Simulated QBER with Eve: {np.mean(qber_with_eve):.3%}")
    print(f"  Theoretical QBER with Eve: 25.000%")
    print(f"  Difference: {abs(np.mean(qber_with_eve) - 0.25):.3%}")

def interactive_mode():
    """Interactive mode for exploring different parameters."""
    print("\n" + "="*70)
    print("INTERACTIVE BB84 STATISTICAL ANALYSIS")
    print("="*70)
    
    while True:
        print("\nOptions:")
        print("1. Run standard analysis (200 sims, 100 bits)")
        print("2. Custom parameters")
        print("3. Quick test (10 sims, 50 bits)")
        print("4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            run_statistical_analysis()
            
        elif choice == "2":
            n_sims = int(input("Number of simulations: ") or 100)
            n_bits = int(input("Bits per simulation: ") or 100)
            
            # Run custom analysis
            print(f"\nRunning {n_sims} simulations with {n_bits} bits each...")
            
            results_no_eve = []
            results_with_eve = []
            
            for i in range(n_sims):
                results_no_eve.append(simulate_bb84_simple(n_bits, with_eve=False))
                results_with_eve.append(simulate_bb84_simple(n_bits, with_eve=True))
            
            qber_no_eve = [r['qber'] for r in results_no_eve]
            qber_with_eve = [r['qber'] for r in results_with_eve]
            
            print(f"\nResults:")
            print(f"  No Eve - Avg QBER: {np.mean(qber_no_eve):.4%}")
            print(f"  With Eve - Avg QBER: {np.mean(qber_with_eve):.4%}")
            print(f"  Theoretical with Eve: 25.0000%")
            
        elif choice == "3":
            print("\nRunning quick test...")
            results = []
            for i in range(10):
                res = simulate_bb84_simple(50, with_eve=True)
                results.append(res['qber'])
            
            print(f"QBER values: {[f'{r:.1%}' for r in results]}")
            print(f"Average: {np.mean(results):.2%}")
            print(f"Theoretical: 25.00%")
            
        elif choice == "4":
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    # Uncomment one of these:
    # run_statistical_analysis()  # For full analysis with plots
    interactive_mode()  # For interactive exploration
