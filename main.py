import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

# 1. St. Petersburg game setup
k = np.arange(1, 11)                 # Toss numbers 1 to 10
outcomes = 2 ** k                    # Payouts: 2, 4, ..., 1024
probs = 1 / (2 ** k)                 # Corresponding probabilities

# 2. Expected value of the gamble
EV = np.sum(outcomes * probs)

# 3. Solve for exponent a such that EU = U(CE)
def solve_utility_function(CE, initial_guess=0.5):
    def error(a):
        U = lambda x: (x**a - 2**a) / (1024**a - 2**a)
        EU = np.sum(probs * U(outcomes))
        return EU - U(CE)
    a = fsolve(error, initial_guess)[0]
    return lambda x: (x**a - 2**a) / (1024**a - 2**a), a

# 4. Define CE ratios
CE_ratio_risk_seeking = 0.8
CE_ratio_risk_averse = 1.5

# Compute absolute CEs
CE_risk_seeking = CE_ratio_risk_seeking * EV
CE_risk_averse = CE_ratio_risk_averse * EV
CE_linear = EV  # By definition

# 5. Solve utility functions
u_risk_seeking, a_rs = solve_utility_function(CE_risk_seeking, initial_guess=0.3)
u_risk_averse, a_ra = solve_utility_function(CE_risk_averse, initial_guess=0.7)
u_linear = lambda x: (x - 2) / (1024 - 2)

# 6. Generate x-values and evaluate utility
x_vals = np.linspace(2, 1024, 500)
u_vals_rs = u_risk_seeking(x_vals)
u_vals_ra = u_risk_averse(x_vals)
u_vals_lin = u_linear(x_vals)

# 7. Plotting
plt.figure(figsize=(10, 6))
plt.plot(
    x_vals, u_vals_lin,
    label=f'Linear (CE = 1.00×EV)',
    color='orange', linestyle='--', linewidth=2
)
plt.plot(
    x_vals, u_vals_rs,
    label=f'Risk-Seeking (CE = {CE_ratio_risk_seeking:.2f}×EV, a ≈ {a_rs:.3f})',
    color='red', linewidth=2
)
plt.plot(
    x_vals, u_vals_ra,
    label=f'Risk-Averse (CE = {CE_ratio_risk_averse:.2f}×EV, a ≈ {a_ra:.3f})',
    color='blue', linewidth=2
)

# Labels and legend
plt.xlabel('Monetary Value (€)')
plt.ylabel('Normalized Utility')
plt.title('Utility Functions: Risk-Seeking vs Risk-Averse vs Linear')
plt.grid(True)
plt.legend()
plt.tight_layout()

# Save figure
plt.savefig('utility_functions_risk_comparison.png')
print("Plot saved as 'utility_functions_relative_ce.png'")
