"""
Test du modèle Obrey avec la mesure BAO Lyman-alpha de DESI DR2 (z_eff = 2,33).

Grandeur testée : D_M / D_H. Ce rapport ne dépend ni de H0 ni de l'horizon
acoustique r_d. Il ne dépend que de la forme de E(z) = H(z)/H0 et de la courbure.

Modèle Obrey (thèse, éq. 9.2), phase x = 1, r = 1 + z :
    E(z)^2 = (-1 + 2 d r - r^2) / (2 (d - 1))
Courbure à cette phase (section 8.2) : Omega_K = -1/(2(d-1)), soit -0,0005005 pour d = 1000.

Mesures DESI DR2 Lyman-alpha (arXiv:2503.14739, section VII) :
    D_H/r_d = 8,632 ± 0,098 (stat) ± 0,026 (syst)
    D_M/r_d = 38,99 ± 0,52 (stat) ± 0,12 (syst)

Python 3 + NumPy + SciPy.
"""
import numpy as np
from scipy.integrate import quad

Z = 2.33

# --- Données DESI DR2 Lyman-alpha ---
DH, sDH = 8.632, np.hypot(0.098, 0.026)
DM, sDM = 38.99, np.hypot(0.52, 0.12)
ratio_obs = DM / DH
# Propagation d'erreur simple (corrélation DH-DM négligée)
sigma_obs = ratio_obs * np.hypot(sDM / DM, sDH / DH)


def DM_sur_DH(E, omega_k):
    """Rapport D_M/D_H à Z, pour E(z) donnée et une courbure Omega_K."""
    chi = quad(lambda z: 1.0 / E(z), 0.0, Z)[0]        # distance comobile / (c/H0)
    if omega_k < 0:                                     # courbure positive (S^3)
        s = np.sqrt(-omega_k)
        dm = np.sin(s * chi) / s
    elif omega_k > 0:
        s = np.sqrt(omega_k)
        dm = np.sinh(s * chi) / s
    else:
        dm = chi
    return dm * E(Z)                                    # D_H = (c/H0) / E(Z)


def E_obrey(d):
    return lambda z: np.sqrt((-1 + 2 * d * (1 + z) - (1 + z) ** 2) / (2 * (d - 1)))


def E_lcdm(z, om=0.315):
    return np.sqrt(om * (1 + z) ** 3 + (1 - om))


print(f"DESI DR2 Lya, z = {Z} : D_M/D_H = {ratio_obs:.3f} ± {sigma_obs:.3f}\n")

r = DM_sur_DH(E_lcdm, 0.0)
print(f"LCDM (Omega_m = 0,315)  : {r:.3f}   écart = {(r - ratio_obs) / sigma_obs:+.1f} sigma")

print("\nModèle Obrey, selon d :")
for d in [10, 100, 1000, 1e4, 1e6]:
    r = DM_sur_DH(E_obrey(d), -1 / (2 * (d - 1)))
    print(f"  d = {d:>9g} : {r:.3f}   écart = {(r - ratio_obs) / sigma_obs:+.1f} sigma")
