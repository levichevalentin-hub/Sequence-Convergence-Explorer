import matplotlib.pyplot as plt
import numpy as np
import os

if not os.path.exists('plots'):
    os.makedirs('plots')


def generate_sequences(n_terms=15):
    seqs = {
        "Fibonacci": [0, 1],
        "Lucas": [2, 1],
        "Pell": [0, 1],
        "Jacobsthal": [0, 1],
        "Tribonacci": [0, 0, 1],
        "Padovan": [1, 1, 1]
    }

    for i in range(len(seqs["Fibonacci"]), n_terms):
        seqs["Fibonacci"].append(seqs["Fibonacci"][-1] + seqs["Fibonacci"][-2])
        seqs["Lucas"].append(seqs["Lucas"][-1] + seqs["Lucas"][-2])
        seqs["Pell"].append(2 * seqs["Pell"][-1] + seqs["Pell"][-2])
        seqs["Jacobsthal"].append(seqs["Jacobsthal"][-1] + 2 * seqs["Jacobsthal"][-2])

    for i in range(len(seqs["Tribonacci"]), n_terms):
        seqs["Tribonacci"].append(sum(seqs["Tribonacci"][-3:]))
        
    for i in range(len(seqs["Padovan"]), n_terms):
        seqs["Padovan"].append(seqs["Padovan"][-2] + seqs["Padovan"][-3])

    return seqs

formulas = {
    "Fibonacci": r"$a_n = a_{n-1} + a_{n-2}$",
    "Lucas": r"$a_n = a_{n-1} + a_{n-2}$",
    "Pell": r"$a_n = 2a_{n-1} + a_{n-2}$",
    "Jacobsthal": r"$a_n = a_{n-1} + 2a_{n-2}$",
    "Tribonacci": r"$a_n = a_{n-1} + a_{n-2} + a_{n-3}$",
    "Padovan": r"$a_n = a_{n-2} + a_{n-3}$"
}


def generate_custom_matrix(coeffs, seed, n_terms):
    k = len(coeffs)
    if n_terms <= k:
        return seed[:n_terms]
    
    matrix = np.zeros((k, k), dtype=object)
    matrix[0, :] = coeffs
    for i in range(1, k):
        matrix[i, i-1] = 1
        
    sequence = list(seed)
    curr_matrix = np.eye(k, dtype=object)
    for _ in range(k, n_terms):
        new_val = np.sum(np.array(coeffs) * np.array(sequence[-k:][::-1]))
        sequence.append(int(new_val))
        
    return sequence

def calculate_ratios(data):
    ratios = {}
    for name, values in data.items():
        ratios[name] = [values[i] / values[i-1] if values[i-1] != 0 else np.nan 
                       for i in range(1, len(values))]
    return ratios

n = 20
#n = int(input("Enter a number for the table -> "))
data = generate_sequences(n)
x = list(range(n))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 12), sharex=True)

for name, values in data.items():
    display_label = f"{name} ({formulas[name]})"
    line, = ax1.plot(x[:len(values)], values, marker='o', label=display_label, linewidth=2)
    
    for i, val in enumerate(values):
        ax1.annotate(f'{val}', (i, val), textcoords="offset points", 
                     xytext=(0, 10), ha='center', fontsize=8, 
                     color=line.get_color(), fontweight='bold')

ax1.set_yscale('log')
ax1.set_title(f'Comparison of sequence growth rates (first {n} numbers)')
ax1.set_ylabel('Value (log scale)')
ax1.legend(loc='upper left')

ratios_data = calculate_ratios(data)
x_ratios = list(range(1, n))

for name, ratios in ratios_data.items():
    ax2.plot(x_ratios, ratios, label=f"Ratio {name}", linestyle='--')

ax2.axhline(y=1.618034, color='r', linestyle=':', label="Golden Ratio (~1.618)")
ax2.set_title("Convergence Analysis (a_n / a_{n-1})")
ax2.set_ylabel("Ratio Value")
ax2.set_xlabel("Ordinal number (n)")
ax2.legend()

plt.tight_layout()

os.makedirs('plots', exist_ok=True) 
plt.savefig('plots/convergence_plot.png')

plt.show()

