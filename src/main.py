#!/usr/bin/env python3
"""
BB84 Quantum Cryptography Simulator - Main Entry Point
"""

import sys
import os

def main():
    """Main entry point for the BB84 simulator."""
    print("="*60)
    print("BB84 QUANTUM CRYPTOGRAPHY SIMULATOR")
    print("="*60)
    
    print("\nAvailable demonstrations:")
    print("1. Basic BB84 protocol (no Eve)")
    print("2. BB84 with eavesdropper (Eve)")
    print("3. Statistical analysis")
    print("4. Run all tests")
    print("5. Exit")
    
    while True:
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            print("\nRunning basic BB84...")
            os.system("python test_fixed.py")
            
        elif choice == "2":
            print("\nRunning BB84 with Eve...")
            os.system("python test_with_eve_fixed.py")
            
        elif choice == "3":
            print("\nRunning statistical analysis...")
            os.system("python stats_bb84.py")
            
        elif choice == "4":
            print("\nRunning comprehensive test suite...")
            print("-"*40)
            os.system("python test_fixed.py")
            print("\n" + "="*40)
            os.system("python test_with_eve_fixed.py")
            print("\n" + "="*40)
            os.system("python final_demo.py")
            
        elif choice == "5":
            print("\nThank you for using BB84 Simulator!")
            print("Project: https://github.com/yourusername/bb84-simulator")
            break
            
        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()
