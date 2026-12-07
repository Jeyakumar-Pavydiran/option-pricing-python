import numpy as np
from pricing import black_scholes, binomial, monte_carlo, call_payoff, put_payoff
c = black_scholes(100,100,.05,.2,1,'call')
p = black_scholes(100,100,.05,.2,1,'put')
assert np.isclose(c,10.450583572185565)
assert np.isclose(c-p,100-100*np.exp(-.05))
assert np.isclose(binomial(100,100,.05,.2,1,'call',american=False),c,atol=.02)
assert binomial(100,100,.05,.2,1,'put') >= binomial(100,100,.05,.2,1,'put',american=False)
assert call_payoff(120,100)==20 and put_payoff(80,100)==20
print('5 verifications reussies')
