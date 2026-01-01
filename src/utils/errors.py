"""
Utility functions for error calculation in BB84
"""

def calculate_qber(alice_bits: list, bob_bits: list) -> float:
    """
    Calculate Quantum Bit Error Rate (QBER).
    
    Args:
        alice_bits: Alice's sifted bits
        bob_bits: Bob's sifted bits
    
    Returns:
        QBER as a float between 0.0 and 1.0
    """
    if not alice_bits or not bob_bits or len(alice_bits) != len(bob_bits):
        return 1.0  # Maximum error if invalid
    
    errors = sum(1 for a, b in zip(alice_bits, bob_bits) if a != b)
    return errors / len(alice_bits)

def estimate_eve_presence(qber: float, threshold: float = 0.25) -> bool:
    """
    Estimate if Eve is present based on QBER.
    
    In ideal BB84, QBER should be:
    - 0% without Eve and perfect channel
    - 25% with Eve intercepting all qubits
    - >25% with both Eve and channel noise
    
    Args:
        qber: Calculated QBER
        threshold: QBER threshold for suspicion (default: 0.25)
    
    Returns:
        True if Eve is suspected, False otherwise
    """
    return qber > threshold

def calculate_secret_key_rate(raw_key_length: int, qber: float, 
                             efficiency: float = 0.5) -> float:
    """
    Calculate estimated secret key rate after error correction and privacy amplification.
    
    Args:
        raw_key_length: Length of sifted key
        qber: Quantum Bit Error Rate
        efficiency: Efficiency of error correction (0.0 to 1.0)
    
    Returns:
        Estimated length of final secret key
    """
    # Simplified formula
    if qber > 0.11:  # Theoretical limit for BB84
        return 0.0
    
    # Account for error correction overhead
    error_correction_loss = qber / efficiency
    
    # Account for privacy amplification
    privacy_amplification_factor = 1 - 2 * qber
    
    # Final key length
    return raw_key_length * privacy_amplification_factor * (1 - error_correction_loss)
