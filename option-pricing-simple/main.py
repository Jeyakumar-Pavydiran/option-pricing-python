import numpy as np
import matplotlib.pyplot as plt
from pricing import black_scholes, monte_carlo, asian, binomial, greeks, trajectories, call_payoff, put_payoff

S0, K, r, sigma, T = 100, 100, 0.05, 0.20, 1
for option in ['call','put']:
    bs = black_scholes(S0,K,r,sigma,T,option)
    mc, se = monte_carlo(S0,K,r,sigma,T,option)
    anti, se_anti = monte_carlo(S0,K,r,sigma,T,option,antithetic=True)
    a, se_a = asian(S0,K,r,sigma,T,option)
    cr = binomial(S0,K,r,sigma,T,option)
    print(option, 'Black-Scholes:', round(bs,4), 'MC:', round(mc,4), 'CRR americain:', round(cr,4), 'Asiatique:', round(a,4))
    print('IC 95% MC:', mc-1.96*se, mc+1.96*se)
    print('MC antithetique:', anti, 'Erreur standard:', se_anti, 'contre', se)
    print('Delta, Gamma, Vega, Theta, Rho:', greeks(S0,K,r,sigma,T,option))

ST = np.linspace(0,200,201)
plt.figure()
plt.plot(ST,call_payoff(ST,K),label='Call')
plt.plot(ST,put_payoff(ST,K),label='Put')
plt.xlabel('Prix final'); plt.ylabel('Payoff'); plt.legend(); plt.grid(); plt.title('Payoffs')

S = trajectories(S0,r,sigma,T,N=10)
plt.figure()
for i in range(10):
    plt.plot(np.linspace(0,T,253),S[i,:])
plt.xlabel('Temps (annees)'); plt.ylabel('Prix'); plt.title('Trajectoires GBM'); plt.grid()

N_values = [100,1000,10000,100000]
prices = []
errors = []
for N in N_values:
    price, se = monte_carlo(S0,K,r,sigma,T,'call',N=N)
    prices.append(price)
    errors.append(1.96*se)
plt.figure()
plt.errorbar(N_values,prices,yerr=errors,fmt='o-',label='Monte Carlo, IC 95%')
plt.axhline(black_scholes(S0,K,r,sigma,T,'call'),label='Black-Scholes',color='red')
plt.xscale('log'); plt.xlabel('Simulations'); plt.ylabel('Prix'); plt.legend(); plt.grid(); plt.title('Convergence')
plt.show()
