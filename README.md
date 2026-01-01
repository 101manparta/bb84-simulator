# BB84 Quantum Key Distribution Simulator

A Python implementation of the BB84 quantum cryptography protocol for educational purposes.

## Features
- Complete BB84 protocol simulation
- Eve (eavesdropper) attack simulations
- Visualization of quantum states and polarization
- Error rate analysis (QBER calculation)
- Interactive Jupyter notebook demos

## Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/bb84-simulator.git
cd bb84-simulator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
## 📊 Theory

BB84 is the first quantum cryptography protocol proposed by Charles Bennett and Gilles Brassard in 1984. This simulator demonstrates the fundamental principles of quantum key distribution:

### Quantum States and Bases
BB84 uses two conjugate bases for encoding quantum bits (qubits):
- **Rectilinear basis (+):** |0⟩ (vertical) and |1⟩ (horizontal)
- **Diagonal basis (×):** |+⟩ (45°) and |-⟩ (135°)

### Protocol Steps
1. **Preparation:** Alice randomly chooses bits (0 or 1) and bases (+ or ×)
2. **Transmission:** Alice sends qubits to Bob through a quantum channel
3. **Measurement:** Bob randomly chooses measurement bases
4. **Sifting:** Alice and Bob publicly compare bases, keeping only matching bits
5. **Error Estimation:** Calculate Quantum Bit Error Rate (QBER)

### Security Mechanism
The security of BB84 relies on fundamental quantum principles:

#### **No-Cloning Theorem**
Quantum states cannot be copied perfectly. Any attempt by Eve to intercept and measure qubits introduces errors.

#### **Heisenberg Uncertainty Principle**
Conjugate observables (like position/momentum or different polarization bases) cannot be measured simultaneously with arbitrary precision.

#### **Eavesdropper Detection**
When Eve intercepts qubits:
- She must randomly choose measurement bases
- 50% chance she chooses wrong basis → gets random result
- When she resends, Bob gets wrong result if his basis differs
- **Result:** QBER increases from 0% to 25%

### Mathematical Foundation

The expected Quantum Bit Error Rate (QBER) with eavesdropping is:




Where:
- P(wrong_basis) = 50% (Eve guesses wrong basis half the time)
- P(error|wrong_basis) = 50% (When basis is wrong, result is random)

### Why 25% QBER Detects Eve

1. **Without Eve:** Perfect quantum channel → QBER ≈ 0%
2. **With Eve:** Intercept-resend attack → QBER ≈ 25%
3. **Threshold:** If QBER > ~11%, secure key distillation is impossible

This 25% error rate serves as a **quantum burglar alarm** - revealing eavesdropper presence without revealing the key itself.

### Practical Considerations

In real implementations:
- **Photon loss** and **detector inefficiency** add to QBER
- **Error correction** and **privacy amplification** are needed
- **Decoy states** prevent photon number splitting attacks
- **Device-independent** variants exist for enhanced security

This simulator provides a simplified but theoretically accurate demonstration of these quantum cryptographic principles.
