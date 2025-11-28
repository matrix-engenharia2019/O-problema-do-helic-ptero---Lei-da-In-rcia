# PARTÍCULA PAIRANDO DURANTE UM INTERVALO DE TEMPO t

import math
import matplotlib.pyplot as plt



# ----------CONSERVAÇÃO DO MOMENTO ANGULAR----------------------------------

# 1. Momento angular de uma partícula em movimento circular:
#    L = m * v * R
#    Como v = ω * R, então:
#    L = m * ω * R²
#
# 2. Conservação do momento angular:
#    Se não há torque externo (nenhuma força tangencial atuando),
#    o momento angular se conserva:
#    L_inicial = L_final
#    m * ω_i * R_i² = m * ω_f * R_f²
#    A massa m se cancela:
#    ω_i * R_i² = ω_f * R_f²
#
# 3. Isolando a velocidade angular final:
#    ω_f = ω_i * (R_i / R_f)²
#
#    Essa relação mostra que, se o raio aumenta (R_f > R_i),
#    a velocidade angular diminui — o corpo "gira mais devagar"
#    para conservar o momento angular total.
# ------------------------------------------------------------


def velocidade_angular_final(omega_inicial_deg_h, R, x):
    Rf = R + x
    omega_final_deg_h = omega_inicial_deg_h * (R / Rf)**2
    return omega_final_deg_h

# Dados
R = 6371000  # raio da Terra [m]
escala = 1 / 10000
altitude = float(input("Altitude em km: "))
t = float(input("Tempo em horas: "))

x = altitude * 1000  # aumento do raio [m]
omega_inicial = 15   # graus por hora (rotação da Terra)
omega_final = velocidade_angular_final(omega_inicial, R, x)

# Cálculo dos deslocamentos angulares em rad
omega_i_rad = omega_inicial * math.pi / 180
omega_f_rad = omega_final * math.pi / 180
theta_i = omega_i_rad * t  # em rad
theta_f = omega_f_rad * t  # em rad (para o corpo em altitude)

# Posições iniciais e finais (em metros)
R_total = R + x
xi, yi = R_total, 0
xf = R_total * math.cos(theta_f)
yf = R_total * math.sin(theta_f)




# --- Distâncias percorridas ---
dist_inicial_m = omega_i_rad * R * t
dist_final_m = omega_f_rad * R_total * t

dist_inicial_km = dist_inicial_m / 1000
dist_final_km = dist_final_m / 1000
dif_km = abs(dist_final_km - dist_inicial_km)

print(f"\nVelocidade angular final: {omega_final:.2f} graus/hora")
print(f"Distância percorrida na superfície: {dist_inicial_km:.2f} km")
print(f"Distância percorrida na altitude: {dist_final_km:.2f} km")
print(f"Diferença: {dif_km:.2f} km")



# --- Gráfico ---
fig, ax = plt.subplots(figsize=(7,7))
ax.set_aspect('equal')

# Desenha a Terra (círculo azul)
terra = plt.Circle((0,0), R * escala, color='lightblue', ec='blue', lw=1.5, label='Terra')
ax.add_artist(terra)

# Desenha o raio até a partícula inicial
ax.plot([0, xi * escala], [0, yi * escala], 'k--', lw=1, label='Raio inicial')

# Desenha o círculo da órbita (altitude)
orbita = plt.Circle((0,0), R_total * escala, color='none', ec='gray', ls='--')
ax.add_artist(orbita)

# Marca a posição inicial e final
ax.plot(xi * escala, yi * escala, 'ro', label='Posição inicial')
ax.plot(xf * escala, yf * escala, 'go', label='Posição final')

# Marcação do raio (linha preta)
ax.plot([0, xi * escala], [0, yi * escala], 'k--')
ax.plot([0, xf * escala], [0, yf * escala], 'k--')

# Texto informativo
ax.text(0.5, 400, f"Altitude: {altitude:.2f} km\nTempo: {t:.2f} h\nA terra girou {1000*dif_km:.2f} metros abaixo da partícula",
        ha='center', va='top', fontsize=9)

# Limites e título
lim = 1.3 * (R_total * escala)
ax.set_xlim(-lim, lim)
ax.set_ylim(-lim, lim)
ax.set_title("Movimento angular em 2D (escala 1:10000)")
ax.legend()
plt.show()

