"""GMRS 100 W filter - ladder simulation (ABCD) with finite component Q.
Topology: C1 series, L1 shunt, C2 series, L2 shunt, C3 series  (5th-order HPF)
          L3 series, C4 shunt, (L4||C5) series, C6 shunt, (L5||C7) series, C8 shunt (7th-order notched LPF)
Run: python gmrs_filter_sim.py   -> prints key numbers, per-part stress at 100 W, saves response plot.
"""
import numpy as np
Z0 = 50.0
QL, QC = 250, 1000          # air-coil Q, high-Q 1111 cap Q (approx @ 465 MHz)
pF, nH = 1e-12, 1e-9
PARTS = dict(C1=4.0*pF, L1=26.01*nH, C2=2.0*pF, L2=20.64*nH, C3=4.7*pF, L3=6.87*nH, C4=15*pF,
             L4=10.14*nH, C5=1.1*pF, C6=16*pF, L5=8.79*nH, C7=3.4*pF, C8=6.5*pF)
LADDER = [("S", ["C1"]), ("P", ["L1"]), ("S", ["C2"]), ("P", ["L2"]), ("S", ["C3"]),
          ("S", ["L3"]), ("P", ["C4"]), ("T", ["L4", "C5"]), ("P", ["C6"]), ("T", ["L5", "C7"]), ("P", ["C8"])]

def z(ref, w):
    v = PARTS[ref]
    return 1j*w*v + w*v/QL if ref[0] == "L" else 1/(1j*w*v) + 1/(w*v*QC)

def run(f):
    """Back-propagate from a 50-ohm load; returns S21, S11 and per-branch (V, I)."""
    w = 2*np.pi*f; V, I = 1+0j, 1/Z0; rec = []
    for kind, refs in reversed(LADDER):
        zz = z(refs[0], w) if kind != "T" else 1/sum(1/z(r, w) for r in refs)
        if kind == "P":
            Ib = V/zz; I += Ib; rec.append((V, Ib))
        else:
            Vb = I*zz; rec.append((Vb, I)); V += Vb
    Vs = V + Z0*I
    return 2/Vs, (V - Z0*I)/(V + Z0*I), list(reversed(rec)), Vs

db = lambda x: 20*np.log10(abs(x))

if __name__ == "__main__":
    for f in (88, 108, 150, 175, 462.55, 465, 467.725, 700, 850, 930, 1395):
        s21, s11, _, _ = run(f*1e6)
        print(f"{f:8.2f} MHz  S21 {db(s21):7.1f} dB   S11 {db(s11):6.1f} dB")
    P = 100; f0 = 465e6; w = 2*np.pi*f0
    s21, s11, rec, Vs = run(f0); k = np.sqrt(4*Z0*P)/abs(Vs); tot = 0
    print(f"\nStress at {P} W, {f0/1e6:.0f} MHz:")
    for (kind, refs), (Vb, Ib) in zip(LADDER, rec):
        for r in refs:
            zz = z(r, w); Ip = Vb/zz if kind in ("P", "T") else Ib
            Pd = abs(Ip*k)**2*zz.real; tot += Pd
            print(f"  {r}: {abs(Vb*k)*1.414:5.0f} V pk  {abs(Ip*k):4.2f} A rms  {Pd:4.2f} W")
    print(f"  total dissipation {tot:.2f} W")
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        f = np.linspace(50e6, 2e9, 3000)
        plt.figure(figsize=(9, 4.5))
        plt.plot(f/1e6, [db(run(x)[0]) for x in f], label="S21")
        plt.plot(f/1e6, [db(run(x)[1]) for x in f], alpha=.6, label="S11")
        plt.axvspan(462.55, 467.725, color="g", alpha=.2, label="GMRS")
        plt.ylim(-110, 2); plt.grid(alpha=.3); plt.xlabel("MHz"); plt.ylabel("dB"); plt.legend()
        plt.tight_layout(); plt.savefig("response.png", dpi=110); print("saved response.png")
    except ImportError:
        pass
