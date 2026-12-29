"""Check the numbers behind Sections 4-7 and 9 of the paper (version 3.5) against the archived outputs in data/metric/.
Version 3 quotes few numbers in the text; this script checks the per-study values that support each statement.

Run: python reproduce/check_extension.py     (seconds, standard library only)

Unlike check_static.py, this script does not reconstruct the results from raw records. It READS the scored and
recomputed outputs of the original studies (EX-GC127 to EX-GC133, copied unchanged from the research repository,
see PROVENANCE.md) and checks that every value quoted in the paper matches them at the precision quoted. It exits
non-zero on any mismatch. The raw records and the recomputation scripts stay in the research repository.
"""
import json
import sys
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'data'
M, T = D / 'metric', D / 'tensor'
J = lambda p: json.loads(p.read_text())
fails = []


def chk(label, value, quoted, tol):
    ok = abs(value - quoted) <= tol
    print(f'{"ok  " if ok else "FAIL"} {label:62s} {value: .6g}   (paper: {quoted})')
    if not ok:
        fails.append(label)


def flag(label, cond):
    print(f'{"ok  " if cond else "FAIL"} {label}')
    if not cond:
        fails.append(label)


# --- 5.1 Clock rates and cell shapes as the vacuum's own variables (GC127 Stage 1) ---
g127 = J(M / 'gc127_results.json')
chk('GC127 gamma (LNO by cell shape)', g127['LNO']['gamma'], 1.0070, 5e-5)
chk('GC127 G_clock / G_tensor', g127['P3']['G_clock_over_G_tensor'], 0.9956, 5e-5)
chk('GC127 normal link / clock (nn/tt)', g127['LNO']['nn_over_tt'], 1.014, 5e-4)
chk('GC127 raw gamma (nothing subtracted)', g127['raw']['solution']['gamma'], 0.334, 5e-4)
chk('GC127 raw uniform / q^2 clock-vs-space cost', g127['raw']['ratio'], 273, 0.5)
chk('GC127 raw response / LNO response', g127['raw']['A_raw_over_A_LNO_scaled'], -0.0066, 5e-5)

c2 = J(M / 'gc127_stage2c_results.json')['rows']
chk('GC127 Stage 2c largest |gauge/TT cost| up to A 0.5 (%)', 100 * max(abs(r['R']) for r in c2), 0.16, 5e-3)
chk('GC127 Stage 2c TT cost per A^2 change at A 0.5 (%)', 100 * (1 - c2[2]['tt_LNO_over_A2'] / c2[0]['tt_LNO_over_A2']), 1.2, 0.05)

# --- 5.1 one nonlinear spinor construction (GC129) ---
g129, p14 = J(M / 'gc129_results.json'), J(M / 'gc129_posthoc_Lt14.json')
flag('GC129 6 of 9 forecasts pass (P1 P2 P4 N1 N3 N4 pass; P3 N2 fail)',
     [g129[k]['passed'] for k in ('P1', 'P2', 'P3', 'P4', 'N1', 'N2', 'N3', 'N4')] == [True, True, False, True, True, False, True, True])
flag('GC129 grid check S1 failed', g129['S1']['passed'] is False)
chk('GC129 r_G (one G), Lt 12', g129['P3']['r_G'], 0.921, 5e-4)
chk('GC129 gamma, Lt 12', g129['P2']['gamma'], 1.017, 5e-4)
chk('GC129 kappa_CN (clock as constraint), A 0.05', g129['P4']['kCN'], 0.009, 5e-4)
chk('GC129 CN/TT at A 0.6', g129['N3']['CN_over_TT_06'], -0.002, 5e-4)
chk('GC129 coordinate-shear cost R, A 0.05', g129['N1']['R005'], 0.022, 5e-4)
chk('GC129 coordinate-shear cost R, A 0.6', g129['N1']['R06'], 0.018, 5e-4)
chk('GC129 NI nonlinear growth', g129['N4']['NI_growth'], 1.04524, 5e-6)
chk('GC129 NI growth, exact EH', g129['N4']['EH'], 1.04535, 5e-6)
chk('GC129 TT wave growth - 1', g129['N2']['tt_ratio_minus_1'], -0.025, 5e-4)
chk('GC129 S1 TT change Lt 10->12 (%)', 100 * (g129['S1']['tt_ratio'] - 1), -3.5, 0.05)
chk('GC129 post hoc Lt 14 r_G', p14['static']['r_G'], 0.986, 5e-4)
chk('GC129 post hoc Lt 14 gamma', p14['static']['gamma'], 0.995, 5e-4)
chk('GC129 post hoc Lt 14 TT growth - 1', p14['tt_growth'] - 1, -0.015, 5e-4)

# --- 5.2 Frame and connection (GC130, GC131) ---
g130, g131 = J(M / 'gc130_results.json'), J(M / 'gc131_results.json')
chk('GC130 axial torsion stiffness K_T (b along z)', g130['B']['z']['K0'], 0.0248, 5e-5)
chk('GC130 K_T / continuum PV forecast (z)', g130['B']['z']['K0_over_cont'], 0.86, 5e-3)
chk('GC130 K_T(q)/K_T(0) - 1, transverse (x)', g130['B']['x']['Kq_over_K0'] - 1, -0.030, 5e-4)
chk('GC130 frame-rotation cost R zx, A 0.05', g130['A']['R']['zx_0.05'], -0.210, 5e-4)
chk('GC130 frame-rotation cost R xy, A 0.05', g130['A']['R']['xy_0.05'], -0.221, 5e-4)
flag('GC130 A1 and A3 failed, A2 and B1-B3 passed',
     [g130[k] for k in ('A1', 'A2', 'A3', 'B1', 'B2', 'B3')] == [False, True, False, True, True, True])
chk('GC131 r at s = 1/sqrt2 (zx)', g131['r']['s0.7071_zx'], 0.61, 5e-3)
chk('GC131 r at s = 1/2 (zx)', g131['r']['s0.5000_zx'], 0.35, 5e-3)
chk('GC131 r at s = 1/2 (xy)', g131['r']['s0.5000_xy'], 0.34, 5e-3)
flag('GC131 sign negative at every s', all(v['large'] < 0 for v in g131['K_A'].values()))

# --- 5.3 Low-frequency dynamics (GC132) ---
g132 = J(M / 'gc132_results.json')
m1, m2 = g132['measures']['1.0'], g132['measures']['0.5']
chk('GC132 G_rad / G_N, s = 1', m1['G_ratio_mean'], 1.026, 5e-4)
chk('GC132 G_rad / G_N, s = 1/2', m2['G_ratio_mean'], 1.004, 5e-4)
chk('GC132 lapse time stiffness / tensor, s = 1 (%)', 100 * m1['eps_N'], 0.13, 5e-3)
chk('GC132 relabelling residual rho_g, s = 1', m1['rho_g'], 0.024, 5e-4)
chk('GC132 relabelling residual rho_g, s = 1/2', m2['rho_g'], 0.0054, 5e-5)
im = lambda m, s: max(abs(v[1]) for v in m['speeds'][s]['v'])
chk('GC132 growth (max Im v), scalar sector, s = 1', im(m1, 'S'), 0.18, 5e-3)
chk('GC132 growth (max Im v), scalar sector, s = 1/2', im(m2, 'S'), 0.09, 5e-3)
chk('GC132 matter coupling to extra modes, s = 1', m1['w_S1']['sum_abs'], 0.113, 5e-4)
chk('GC132 matter coupling to extra modes, s = 1/2', m2['w_S1']['sum_abs'], 0.054, 5e-4)
flag('GC132 9 of 10 scored predictions pass, D5 at s = 1/2 fails',
     sorted(g132['scores'].items()) == sorted({**{k: 'pass' for k in g132['scores']}, 'D5 s=1/2': 'FAIL'}.items()))

# --- 5.4 Random substrate (GC128 Stage 2, GC133) ---
g128 = J(M / 'gc128_stage2_scores.json')['scores']
chk('GC128 regular-lattice shape cost K_R(0) per area', g128['Q2']['KR0'], 0.6175, 5e-5)
chk('GC128 regular-ticks cost K_S(0)', g128['Q3']['value']['mean'], 0.489, 5e-4)
chk('GC128 random-substrate spread slope with L', g128['Q4']['slope'], -1.05, 5e-3)
chk('GC128 random clock-vs-space uniform cost', g128['G2']['values'][0]['mean'], -0.0033, 5e-5)
a133 = J(M / 'gc133A_results.json')['scores']
flag('GC133 Stage A: A3 failed, others passed', a133 == {'A1': 'pass', 'A2': 'pass', 'A3': 'FAIL', 'A4': 'pass', 'A5': 'pass', 'A6': 'pass'})
d133 = J(M / 'gc133D_results.json')
chk('GC133D random mean, off, L 10', d133['table']['10|off']['mean'], -0.00007, 5e-6)
chk('GC133D random SE, off, L 10', d133['table']['10|off']['sem'], 0.00023, 5e-6)
chk('GC133D regular lattice, off, L 10', d133['table']['10|off']['K_R_L'], 0.00397, 5e-6)
chk('GC133D separation (SE)', d133['table']['10|off']['z_vs_R'], 17.7, 0.05)
e133 = J(M / 'gc133E_results.json')
chk('GC133E 4D random mean', e133['mean'], -0.0015, 5e-5)
chk('GC133E 4D random SE', e133['sem'], 0.0008, 5e-5)
chk('GC133E 4D regular lattice, box 4', e133['K_R_L4'], 0.0098, 5e-5)
chk('GC133E 4D regular lattice, large box', e133['K_R_inf'], 0.0114, 5e-5)
chk('GC133E separation (SE)', e133['z_vs_R'], 13.6, 0.05)

# --- Figure 6: graviton-mass term against s (GC124, already in data/tensor) ---
g124 = J(T / 'gc124_results.json')['A']['designs']['A']
chk('GC124 m_g/mu, s = 1/2', g124['s=1/2 L28']['mg_over_mu'], 2.05, 5e-3)

# --- Version 3: studies GC134-GC141 ---
g134 = J(M / 'gc134_results.json')
chk('GC134 one-G ratio r_G on the converged grid (paper: 0.4%)', g134['C3']['r_G'], 0.996, 5e-4)
flag('GC134 grid-convergence checks C1-C5 pass (C6 linear cross-check failed)', all(g134[k]['passed'] for k in ('C1', 'C2', 'C3', 'C4', 'C5')) and not g134['C6']['passed'])
g135 = J(M / 'gc135_results.json')
r = g135['runs']['k0.1_L20']['blocks']
chk('GC135 TT speed at k = mu, + polarisation (paper: within 0.1%)', r['P']['v'][0][0], 1.0007, 5e-5)
chk('GC135 TT speed at k = mu, x polarisation', r['C']['v'][0][0], 1.0007, 5e-5)
chk('GC135 G_rad / G_N at k = mu', g135['runs']['k0.1_L20']['G_rad_mean'], 1.026, 5e-4)
chk('GC135 growth (max Im v) at k = mu', g135['growth']['k0.1_L20']['max_im_v'], 0.183, 5e-4)
g136 = J(M / 'gc136_results.json')
flag('GC136 all scored forecasts pass', all(v in (True, 'pass') for k, v in g136['scores'].items() if not k.endswith(('_points', '_ratio'))))
g137 = J(M / 'gc137_results.json')
flag('GC137 all gates and forecasts pass', all(g137['scores'].values()))
chk('GC137 4D extensive shape term, random (consistent with 0)', g137['readings']['a']['z'], 0.43, 5e-3)
g140 = J(M / 'gc140_results.json')
flag('GC140 F1-F3 pass, gates G1/G2 failed', g140['scores'] == {'G1': False, 'G2': False, 'F1': True, 'F2': True, 'F3': True})
chk('GC140 one covariant action fit p-value', g140['fit3']['p'], 0.99, 5e-3)
chk('GC140 Newton shift / continuum (paper: within roughly 30-60%)', g140['readings']['dkappa_over_kappa_cont'], -0.59, 5e-3)
g141 = J(M / 'gc141_results.json')
flag('GC141 all gates, forecasts and control pass', all(g141['verdicts'].values()))
chk('GC141 leftover / TT response (paper: below 1e-4)', g141['F4']['rho'], 5.2e-5, 5e-6)
g142 = J(M / 'gc142_results.json')
flag('GC142 all gates, recompute checks and forecasts pass', all(v == 'pass' for v in g142['scores'].values()))
chk('GC142 photon K / Dirac-Kahler K, rule G, L64 (paper: about a quarter, opposite sign)', g142['table']['L64_G']['ratio_to_DK'], -0.246, 2e-3)
chk('GC142 K_DK / (K_DK + K_photon), rule G, L64 (paper: G about a third larger)', 4.8585 / g142['table']['L64_G']['K_total'], 1.326, 2e-3)

g144 = J(M / 'gc144_results.json')
flag('GC144 all four forecasts pass', all(g144['forecasts'][k]['score'] == 'pass' for k in ('F1_s0.5', 'F1_s1.0', 'F1_s2.0', 'F2_s2.0', 'F3', 'F4')))
for sc in ('0.5', '1.0', '2.0'):
    chk(f'GC144 3D noise slope vs N, s {sc} (paper: square-root law, -0.5)', g144['forecasts'][f'F1_s{sc}']['slope'], -0.5, 0.075)
chk('GC144 4D amplitude alpha, s 1 (paper: about 2)', g144['forecasts']['F3']['alpha'], 2.0, 0.2)
chk('GC144 alpha / 0.015 (paper: about a hundred times too large)', g144['forecasts']['F3']['alpha'] / 0.015, 140, 45)
p4 = g144['points']['d4_L4_s1.0']
chk('GC144 4D noise / vacuum energy per event (paper: about a tenth)', p4['sigma'] / p4['mean_density'], 0.13, 0.03)
chk('GC144 4D vacuum energy per event x 8 pi G (paper: about seventeen)', p4['mean_density'] * g144['eight_pi_G']['1.0'], 17, 0.5)
g145 = J(M / 'gc145_results.json')
flag('GC145 H1-H3 pass, H4 box check fails', [g145['forecasts'][k]['score'] for k in ('H1', 'H2', 'H3', 'H4')] == ['pass', 'pass', 'pass', 'FAIL'])
chk('GC145 3D amplitude exponent in s (paper: about the square)', g145['forecasts']['H3']['value'], 2.0, 0.15)
s4 = (0.015 / g144['forecasts']['F3']['alpha']) ** (1 / (g145['forecasts']['H1']['slope'] + 2))
chk('GC145 reading: 4D s for alpha 0.015 (paper: 6-8x lighter, 1/s)', 1 / s4, 7, 1)

print('\nall quoted numbers match' if not fails else f'\n{len(fails)} mismatch(es): {fails}')
sys.exit(1 if fails else 0)
