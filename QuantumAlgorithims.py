from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import QFT
from qiskit.quantum_info import SparsePauliOp
# from qiskit.primitives import Estimator
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator
from qiskit.visualization import plot_histogram
from qiskit.primitives import BackendEstimatorV2
from qiskit_ibm_runtime import EstimatorV2 as Estimator
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator
import numpy as np
import matplotlib.pyplot as plt

# =========================
# CONFIG
# =========================
SHOTS = 1024
backend = AerSimulator()

# =========================
# CORE EXECUTION
# =========================
def run(qc, title=""):
    print("\n==============================")
    print(f"{title} - Circuit Diagram:\n")
    print(qc.draw("text"))  # Show circuit diagram

    qc = qc.copy()
    qc.measure_all()

    tqc = transpile(qc, backend)
    result = backend.run(tqc, shots=SHOTS).result()
    counts = result.get_counts()

    print("\nResults:", counts)

    plot_histogram(counts)
    plt.title(title)
    plt.show()


def estimate(qc, H):
    estimator = Estimator()
    val = estimator.run([(qc, H)]).result()[0].data.evs
    return val

# =========================================================
# CATEGORY 1: SEARCH & AMPLIFICATION
# =========================================================
def grover():
    qc = QuantumCircuit(2)
    qc.h([0,1]); qc.cz(0,1)
    qc.h([0,1]); qc.x([0,1]); qc.cz(0,1); qc.x([0,1]); qc.h([0,1])
    run(qc, "1. Grover")


def amplitude_amplification():
    qc = QuantumCircuit(2)
    qc.h([0,1]); qc.cz(0,1)
    qc.h([0,1]); qc.x([0,1]); qc.cz(0,1); qc.x([0,1]); qc.h([0,1])
    run(qc, "2. Amplitude Amplification")


def quantum_counting():
    qc = QuantumCircuit(4)
    qc.h(range(3)); qc.h(3)
    qc.append(QFT(3, inverse=True), range(3))
    run(qc, "3. Quantum Counting")


def amplitude_estimation():
    qc = QuantumCircuit(4)
    qc.h(range(3)); qc.h(3)
    qc.append(QFT(3, inverse=True), range(3))
    run(qc, "4. Amplitude Estimation")

# =========================================================
# CATEGORY 2: ORACLE ALGORITHMS
# =========================================================
def deutsch_jozsa():
    qc = QuantumCircuit(3)
    qc.x(2); qc.h([0,1,2])
    qc.cx(0,2); qc.cx(1,2)
    qc.h([0,1])
    run(qc, "5. Deutsch-Jozsa")


def bernstein_vazirani():
    qc = QuantumCircuit(4)
    qc.x(3); qc.h(range(4))
    qc.cx(0,3); qc.cx(2,3)
    qc.h(range(3))
    run(qc, "6. Bernstein-Vazirani")

# =========================================================
# CATEGORY 3: PERIOD FINDING
# =========================================================
def simon():
    qc = QuantumCircuit(4)
    qc.h([0,1]); qc.cx(0,2); qc.cx(1,3); qc.h([0,1])
    run(qc, "7. Simon")


def shor():
    qc = QuantumCircuit(4)
    qc.h(range(4))
    qc.append(QFT(4, inverse=True), range(4))
    run(qc, "8. Shor")


# =========================================================
# CATEGORY 4: PHASE ESTIMATION
# =========================================================
def qpe():
    qc = QuantumCircuit(4)
    qc.h([0,1,2]); qc.x(3)
    qc.cp(np.pi/2,0,3); qc.cp(np.pi/4,1,3); qc.cp(np.pi/8,2,3)
    qc.append(QFT(3, inverse=True), [0,1,2])
    run(qc, "9. QPE")


def iqpe():
    qc = QuantumCircuit(2)
    qc.h(0); qc.cp(np.pi/2,0,1)
    run(qc, "10. IQPE")


def hhl():
    qc = QuantumCircuit(2)
    qc.h([0,1])
    run(qc, "11. HHL")


def vqd():
    qc = QuantumCircuit(2)
    qc.ry(1.0,0); qc.ry(1.0,1); qc.cx(0,1)
    run(qc, "12. VQD")

# =========================================================
# CATEGORY 5: SIMULATION
# =========================================================
def trotter():
    qc = QuantumCircuit(2)
    for _ in range(3):
        qc.cx(0,1); qc.rx(0.3,0); qc.cx(0,1)
    run(qc, "13. Trotter")


def lcu():
    qc = QuantumCircuit(3)
    qc.ry(np.pi/3,0); qc.cx(0,1)
    run(qc, "14. LCU")


def vqs():
    qc = QuantumCircuit(2)
    qc.ry(0.3,0); qc.ry(0.3,1); qc.cx(0,1)
    run(qc, "15. VQS")

# =========================================================
# CATEGORY 6: SAMPLING
# =========================================================
def random_sampling():
    qc = QuantumCircuit(4)
    for _ in range(3):
        for q in range(4):
            qc.rx(np.random.rand(), q)
        qc.cx(0,1); qc.cx(1,2); qc.cx(2,3)
    run(qc, "16. Random Sampling")


def boson():
    qc = QuantumCircuit(3)
    qc.h(range(3)); qc.cx(0,1); qc.cx(1,2)
    run(qc, "17. Boson Sampling")


def gaussian_boson():
    qc = QuantumCircuit(3)
    qc.rx(1.0,0); qc.rx(1.0,1); qc.rx(1.0,2)
    qc.cx(0,1); qc.cx(1,2)
    run(qc, "18. Gaussian Boson")

# =========================================================
# CATEGORY 7: HSP
# =========================================================
def hsp():
    qc = QuantumCircuit(2)
    qc.h([0,1])
    run(qc, "19. HSP")


# =========================================================
# CATEGORY 8: OPTIMIZATION
# =========================================================
def qaoa():
    qc = QuantumCircuit(2)
    qc.h([0,1])
    qc.rzz(np.pi/2,0,1)
    qc.rx(np.pi/3,0); qc.rx(np.pi/3,1)

    H = SparsePauliOp.from_list([("ZZ",1)])
    print("QAOA Energy:", estimate(qc, H))

    run(qc, "20. QAOA")


def gas():
    qc = QuantumCircuit(2)
    qc.h([0,1]); qc.cz(0,1)
    run(qc, "21. Grover Adaptive Search")


def quantum_walk():
    qc = QuantumCircuit(3)
    qc.h(range(3))
    qc.swap(0,1); qc.swap(1,2)
    run(qc, "22. Quantum Walk")

# =========================================================
# CATEGORY 9: QML
# =========================================================
def qsvm():
    qc = QuantumCircuit(2)
    qc.h([0,1]); qc.cz(0,1)
    run(qc, "23. QSVM")


def qpca():
    qc = QuantumCircuit(2)
    qc.h(0)
    run(qc, "24. qPCA")

# =========================================================
# CATEGORY 10: VARIATIONAL
# =========================================================
def vqe():
    qc = QuantumCircuit(1)
    qc.ry(1.2,0)

    H = SparsePauliOp.from_list([("Z",1),("X",0.5)])
    print("VQE Energy:", estimate(qc, H))

    run(qc, "25. VQE")

# =========================
# MAIN
# =========================
if __name__ == "__main__":
    algos = [
        grover, amplitude_amplification, quantum_counting, amplitude_estimation,
        deutsch_jozsa, bernstein_vazirani,
        simon, shor,
        qpe, iqpe, hhl, vqd,
        trotter, lcu, vqs,
        random_sampling, boson, gaussian_boson,
        hsp,
        qaoa, gas, quantum_walk,
        qsvm, qpca,
        vqe
    ]

    for algo in algos:
        algo()

print("\n All 25 algorithms executed with circuit diagrams.")