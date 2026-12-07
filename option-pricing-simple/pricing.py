import numpy as np
from scipy.stats import norm


def call_payoff(ST, K):
    return np.maximum(ST - K, 0)


def put_payoff(ST, K):
    return np.maximum(K - ST, 0)


def black_scholes(S0, K, r, sigma, T, option_type, q=0):
    d1 = (np.log(S0/K) + (r-q+sigma**2/2)*T)/(sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    if option_type == 'call':
        return S0*np.exp(-q*T)*norm.cdf(d1)-K*np.exp(-r*T)*norm.cdf(d2)
    elif option_type == 'put':
        return K*np.exp(-r*T)*norm.cdf(-d2)-S0*np.exp(-q*T)*norm.cdf(-d1)
    raise ValueError('Type option invalide')


def payoff(ST, K, option_type):
    if option_type == 'call':
        return call_payoff(ST, K)
    elif option_type == 'put':
        return put_payoff(ST, K)
    raise ValueError('Type option invalide')


def monte_carlo(S0, K, r, sigma, T, option_type, N=10000, q=0, antithetic=False):
    rng = np.random.default_rng(42)
    Z = rng.standard_normal(N)
    ST = S0*np.exp((r-q-sigma**2/2)*T + sigma*np.sqrt(T)*Z)
    gains = np.exp(-r*T)*payoff(ST, K, option_type)
    if antithetic:
        # N/2 paires pour conserver le meme nombre total de prix simules.
        if N % 2 != 0:
            raise ValueError('N doit etre pair')
        Z = Z[:N//2]
        ST1 = S0*np.exp((r-q-sigma**2/2)*T + sigma*np.sqrt(T)*Z)
        ST2 = S0*np.exp((r-q-sigma**2/2)*T - sigma*np.sqrt(T)*Z)
        gains = np.exp(-r*T)*(payoff(ST1,K,option_type)+payoff(ST2,K,option_type))/2
    prix = np.mean(gains)
    erreur = np.std(gains, ddof=1)/np.sqrt(len(gains))
    return prix, erreur


def trajectories(S0, r, sigma, T, N=10000, M=252, q=0):
    rng = np.random.default_rng(42)
    dt = T/M
    S = np.zeros((N, M+1))
    S[:, 0] = S0
    for t in range(1, M+1):
        Z = rng.standard_normal(N)
        S[:, t] = S[:, t-1]*np.exp((r-q-sigma**2/2)*dt+sigma*np.sqrt(dt)*Z)
    return S


def asian(S0, K, r, sigma, T, option_type, N=10000, M=252, q=0):
    S = trajectories(S0,r,sigma,T,N,M,q)
    # Moyenne des observations futures, sans le prix initial.
    moyenne = np.mean(S[:, 1:], axis=1)
    gains = np.exp(-r*T)*payoff(moyenne,K,option_type)
    return np.mean(gains), np.std(gains,ddof=1)/np.sqrt(N)


def binomial(S0,K,r,sigma,T,option_type,M=200,q=0,american=True):
    dt = T/M
    u = np.exp(sigma*np.sqrt(dt))
    d = 1/u
    p = (np.exp((r-q)*dt)-d)/(u-d)
    if not 0 <= p <= 1:
        raise ValueError('Probabilite CRR invalide : augmenter M')
    V = np.zeros(M+1)
    for j in range(M+1):
        ST = S0*u**j*d**(M-j)
        V[j] = payoff(ST,K,option_type)
    # Remonter de la maturite vers aujourd'hui.
    for i in range(M-1,-1,-1):
        for j in range(i+1):
            V[j] = np.exp(-r*dt)*(p*V[j+1]+(1-p)*V[j])
            if american:
                S = S0*u**j*d**(i-j)
                V[j] = max(V[j],payoff(S,K,option_type))
    return V[0]


def greeks(S0,K,r,sigma,T,option_type,q=0):
    d1 = (np.log(S0/K)+(r-q+sigma**2/2)*T)/(sigma*np.sqrt(T))
    d2 = d1-sigma*np.sqrt(T)
    gamma = np.exp(-q*T)*norm.pdf(d1)/(S0*sigma*np.sqrt(T))
    vega = S0*np.exp(-q*T)*norm.pdf(d1)*np.sqrt(T)/100
    theta_base = -S0*np.exp(-q*T)*norm.pdf(d1)*sigma/(2*np.sqrt(T))
    if option_type == 'call':
        delta = np.exp(-q*T)*norm.cdf(d1)
        theta = theta_base-r*K*np.exp(-r*T)*norm.cdf(d2)+q*S0*np.exp(-q*T)*norm.cdf(d1)
        rho = K*T*np.exp(-r*T)*norm.cdf(d2)/100
    elif option_type == 'put':
        delta = -np.exp(-q*T)*norm.cdf(-d1)
        theta = theta_base+r*K*np.exp(-r*T)*norm.cdf(-d2)-q*S0*np.exp(-q*T)*norm.cdf(-d1)
        rho = -K*T*np.exp(-r*T)*norm.cdf(-d2)/100
    else:
        raise ValueError('Type option invalide')
    return delta,gamma,vega,theta/365,rho
