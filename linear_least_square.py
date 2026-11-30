import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({'font.size': 18})

#Making a seperate function to calculate delta
def delta(x, y):
    N = len(x)

    delta = (N * np.sum(x**2)) - (np.sum(x))**2
    return delta
    
#Making the function for m
def m(x, y):
    N = len(x)

    m = (1 / delta(x, y)) * ( (N * np.sum(x * y) ) - (np.sum(x) * np.sum(y) )  )
    return m
    

def b(x, y):
    N = len(x)

    b = (1 / delta(x, y)) * ( (np.sum(x**2) * np.sum(y) ) - (np.sum(x) * np.sum(x * y) )  )
    return b
    

def sigma_y(x, y):
    if len(x) == len(y):
        N = len(x)
    else:
        print('Check dimensions of x and y')
        return

    sigma_y = np.sqrt( (1 / (N-2)) * ( np.sum( (y - (m(x, y) * x) - b(x, y) )**2)))

    return sigma_y


def sigma_m(x, y):
    if len(x) == len(y):
        N = len(x)
    else:
        print('Check dimensions of x and y')
        return

    sigma_m = sigma_y(x, y) * np.sqrt(N / delta(x, y))

    return sigma_m


def sigma_b(x, y):
    if len(x) == len(y):
        N = len(x)
    else:
        print('Check dimensions of x and y')
        return

    sigma_b = sigma_y(x, y) * np.sqrt( np.sum(x**2) / delta(x, y))

    return sigma_b

#Weight function
def weights(yerr):
    return 1 / yerr**2

#Making the Delta function
def delta_wtd(x, y, yerr):
    w = weights(yerr)

    delta_w = (np.sum(w) * np.sum(w * x**2)) - (np.sum(w * x))**2

    return delta_w


#Making the m_wtd function
def m_wtd(x, y, yerr):
    w = weights(yerr)

    m_w = (1 / delta_wtd(x, y, yerr)) * ( (np.sum(w) * np.sum(w* x * y) ) - (np.sum(w * x) * np.sum(w * y) )  )

    return m_w

#Making the b_wtd function
def b_wtd(x, y, yerr):
    w = weights(yerr)

    b_w = (1 / delta_wtd(x, y, yerr)) * ( (np.sum(w * x**2) * np.sum(w * y) ) - (np.sum(w * x) * np.sum(w * x * y) ))

    return b_w


#Making the sigma_m_wtd function
def sigma_m_wtd(x,y, yerr):
    w = weights(yerr)

    sigma_m_w = np.sqrt(np.sum(w) / delta_wtd(x, y, yerr))

    return sigma_m_w


#Making the sigma_b_wtd function
def sigma_b_wtd(x,y, yerr):
    w = weights(yerr)

    sigma_b_w = np.sqrt( np.sum(w * x**2) / delta_wtd(x, y, yerr))

    return sigma_b_w
