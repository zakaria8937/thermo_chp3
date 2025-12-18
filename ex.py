import numpy as np
P=7
T_c=405.45
T=313.15
T_r=T/T_c
print("T_r=",T_r)
w=0.256
P_c=1.1353*(10**2)
R=0.08314
a=0.45724*((R**2)*(T_c**2))/P_c
print("a=",a)
b=0.07780*((R*T_c)/P_c)
print(b)
k=0.37464+1.54226*w -0.26992*(w**2)
print("k=",k)
alpha=((1+(k*(1-T_r**0.5))))**2
print("alpha =",alpha)
a_T=a*alpha
print("a_T=",a_T)
A = P
B = (P*b) - (R*T)
C = (-3*P*(b**2)) - (2*R*T*b) + a_T
D = P*b**3 + R*T*b**2 - a_T*b
coeffs = [A, B, C, D]
Vm = np.roots(coeffs)
print(Vm)