# Mathematical Sequence Convergence Explorer

A Python tool to visualize and analyze the growth rates and convergence ratios of famous mathematical sequences (Fibonacci, Lucas, Pell, etc.).

##  Features
* **Multi-Sequence Generation:** Calculates terms for Fibonacci, Lucas, Pell, Jacobsthal, Tribonacci, and Padovan sequences.
* **Growth Visualization:** Compares growth rates using a logarithmic scale to handle exponential divergence.
* **Convergence Analysis:** Plots the ratio of consecutive terms (a_n / a_{n-1}) to visualize convergence toward constants like the Golden Ratio.
* **Matrix Logic:** Includes a custom matrix-based generator for arbitrary linear recurrences.

##  Visualizations
![Sequence Analysis](plots/convergence_plot.png)

## 🛠️ Installation
1. Clone the repo: `git clone https://github.com/yourusername/sequence-convergence-explorer.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the script: `python src/sequence_visualizer.py`