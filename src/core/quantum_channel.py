"""
Quantum Channel - Simulates the transmission of qubits
"""

import numpy as np

class QuantumChannel:
    """Simulates a quantum channel with optional noise and eavesdropping."""
    
    def __init__(self, error_rate: float = 0.0):
        """
        Args:
            error_rate: Probability of random error in transmission (0.0 to 1.0)
        """
        self.error_rate = error_rate
        self.eavesdropper = None
        self.transmission_history = []
        
    def send(self, qubits: list) -> list:
        """
        Send qubits through the channel.
        Can introduce errors based on error_rate.
        """
        received_qubits = qubits.copy()
        
        # Apply transmission errors with given probability
        for i in range(len(received_qubits)):
            if np.random.random() < self.error_rate:
                received_qubits[i] = self._introduce_error(received_qubits[i])
                
        # Log transmission
        self.transmission_history.append({
            'sent': qubits[:5],  # Store first 5 for logging
            'received': received_qubits[:5],
            'error_rate': self.error_rate
        })
        
        return received_qubits
    
    def send_with_eavesdrop(self, qubits: list, eavesdropper) -> list:
        """Send qubits with eavesdropper interception."""
        if not eavesdropper:
            return self.send(qubits)
            
        print(f"  🔓 {eavesdropper.name} intercepting {len(qubits)} qubits...")
        
        # Eve intercepts the qubits
        intercepted_bits, intercepted_bases = eavesdropper.intercept(qubits)
        
        # Eve prepares new qubits based on her measurement
        resent_qubits = eavesdropper.resend(intercepted_bits, intercepted_bases)
        
        # Send through noisy channel
        return self.send(resent_qubits)
    
    def _introduce_error(self, qubit: str) -> str:
        """Introduce a random error to a qubit."""
        error_map = {
            '|0⟩': '|1⟩',
            '|1⟩': '|0⟩',
            '|+⟩': '|-⟩',
            '|-⟩': '|+⟩'
        }
        return error_map.get(qubit, qubit)
    
    def set_eavesdropper(self, eve):
        """Set an eavesdropper (Eve) to intercept the channel."""
        self.eavesdropper = eve
    
    def get_stats(self) -> dict:
        """Get channel statistics."""
        return {
            'error_rate': self.error_rate,
            'has_eavesdropper': self.eavesdropper is not None,
            'transmissions': len(self.transmission_history)
        }
