import matplotlib.pyplot as plt
import numpy as np 

def omega_n(n, k=2.0, m=1.5, N=12):
    return 2 * np.sqrt(k/m) * np.abs(np.sin((n*np.pi)/(2*(N+1))))

# C
modos = np.array([1, 6, 12])
N_masas = 12
amplitud_max = 0.5 

fig, ax = plt.subplots(len(modos), 1, figsize=(8, 6))


for i in range(len(modos)):
    n = modos[i]

    pos_equilibrio = np.arange(1, N_masas + 1)
    
    desplazamiento = amplitud_max * np.sin(pos_equilibrio * n * np.pi / (N_masas + 1))
    
    ax[i].plot(pos_equilibrio, np.zeros(N_masas), 'o', color='lightgray', markersize=8, label='Equilibrio')
    ax[i].quiver(pos_equilibrio, np.zeros(N_masas), desplazamiento, np.zeros(N_masas), 
                 angles='xy', scale_units='xy', scale=1, color='blue', label='Vector Desplazamiento', width=0.003, headwidth=3)
    ax[i].plot(pos_equilibrio + desplazamiento, np.zeros(N_masas), 'o', color='red', markersize=8, label='Masa Desplazada')
    ax[i].set_title(f'Modo {n}')
    ax[i].set_xlabel('Posición en la cadena')
    ax[i].set_ylabel('Amplitud')
    ax[i].set_yticks([])
    ax[i].legend(loc='upper right')

plt.tight_layout()
plt.show()

# D

modos = [1, 6, 12]
def posicion_perpendicular_jn(j, n, t, N=12, A=1):
    omega = omega_n(n, N=N)
    return A * np.cos(omega * t) * np.sin(j * n * np.pi / (N + 1))

fig, ax = plt.subplots(ncols=3, nrows=4, figsize=(10, 6))
tiempo = np.linspace(0, 10, 100)
for i in range(len(modos)):
    n = modos[i]
    for j in range(4):
        t = tiempo[j * 25]
        posiciones = [posicion_perpendicular_jn(m+1, n, t) for m in range(12)]
        ax[j, i].scatter(range(1, 13), posiciones, marker='o')
        ax[j, i].set_title(f'Modo {n} en t={t:.2f}s')
        ax[j, i].set_xlabel('Masa')
        ax[j, i].set_ylabel('$X_{j}^{(n)}$')
        ax[j, i].set_ylim(-1.5, 1.5)
plt.tight_layout()
plt.show()