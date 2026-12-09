# Option Pricing Lab — Python

Quantitative finance project in Python focused on financial derivatives pricing and numerical methods.

The project covers European, American and Asian option pricing using the Black-Scholes model, Monte Carlo simulations and the Cox-Ross-Rubinstein (CRR) binomial model.

It also includes option Greeks, sensitivity analysis, variance reduction techniques and numerical convergence analysis.

**Technologies:** Python, NumPy, SciPy and Matplotlib.

The project also covers option Greeks, variance reduction techniques and numerical convergence analysis using NumPy, SciPy and Matplotlib.

## Models
- European calls and puts: Black–Scholes and Monte Carlo.
- American calls and puts: Cox–Ross–Rubinstein binomial tree.
- Asian calls and puts: fixed-strike arithmetic average of future monitoring prices, simulated with geometric Brownian motion.
- European analytical Greeks (Vega and Rho per percentage point, Theta per calendar day).
- Antithetic sampling for European Monte Carlo, standard errors and approximate 95% confidence intervals.
- Matplotlib payoff, path and convergence plots.

## Run
```bash
python -m pip install -r requirements.txt
python main.py
python verification.py
```

`pricing.py` contains the models, `main.py` runs examples and plots, and `verification.py` checks reference values and pricing relationships.

## Assumptions and limitations
Positive spot, strike, maturity and volatility; constant rates, volatility and continuous dividend yield; risk-neutral GBM; no transaction costs. Inputs are illustrative, not calibrated market data. Asian monitoring is discrete. Monte Carlo confidence intervals are approximate; antithetic standard errors use independent pair averages. The convergence plot uses a fixed seed for reproducibility. This is a learning project, not a production pricing system.
