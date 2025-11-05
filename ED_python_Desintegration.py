import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

def champVecteur(h,x,y):
    X,Y = np.meshgrid(x,y)
    dydx = h(Y,X)
    dx = np.ones(Y.shape)
    dy=dydx*dx
    length = np.sqrt(dx*dx+dy*dy)
    dx=dx/length
    dy=dy/length
    
    plt.quiver(X,Y,dx,dy,angles='xy', scale=25., minshaft=5.)
    plt.xlabel('x')
    plt.ylabel('y')


k = 0.3

# function calculant la dérivée dy/dx
def p(y,x):
    dydx = -k * y   # Exemple de la désintégration radioactive
    return dydx

def fsol(x):
    return np.exp(-k*x)

# vecteur de variable x et y pour l'affichage du champ vecteur
xa = np.linspace(0,20, 20)
ya = np.linspace(0 ,1, 20)
champVecteur(p, xa, ya)

# solution python
x0 = 0.  # condition initiale 
y0 = 5.  # condition initiale
xn = 20 # point d'arrivée

xx = np.linspace(x0, xn)
yy = odeint(p, y0, xx)

print("Solution exacte y = ",yy[-1])

# affichage du résultat python
plt.plot(xx,fsol(xx),'b--',label='sol. exacte')

plt.show()

