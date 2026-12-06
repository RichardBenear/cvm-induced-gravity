"""Static-interaction check for the Counted-Vacuum Model (CVM, our construction).

One command:   python reproduce/check_static.py

It RECONSTRUCTS (from committed records; it does not rerun any simulation):

  1. GC92  The frozen, held-out planar force comparison. Two equal static Dirac-Kahler (DK) mass defects in one
           periodic box. The forecast contracts the calibrated defect charges with a mean-zero periodic Green matrix
           built from the archived vacuum kernel Pi(k). It is compared with the energies from exact relaxation of the
           counted lapse N. Both cell-rate rules (G, A); strengths 0.03, 0.02, 0.01; d = 4-16.
  2. GC95  The original amplitude residual for two rest Skyrme knots in the DK vacuum: measured pull / frozen
           active-charge forecast (about 0.956, i.e. the registered 4.4% miss), the axis exponent (about -2.007), and
           the post hoc passive-charge reading (measured / forecast / (Q_passive / Q_active)).

The numbers it prints are compared with reproduce/expected.json; the exit code is non-zero on any mismatch.
Only numpy is needed. No code from the Model-Gc repository is imported.
"""
import json, math, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D92, D95 = ROOT / 'data' / 'gc92', ROOT / 'data' / 'gc95'


def gc92():
    """Return worst relative energy and force misses per (rule, strength), plus the attraction check."""
    cal = json.loads((D92 / 'calibration.json').read_text())
    res = json.loads((D92 / 'results.json').read_text())['runs']
    L = LT = 32                                    # 32 planes; 32 = transverse normalisation used by the GC92 engine
    x = np.arange(L)
    out = {}
    for rule in 'GA':
        Pi = {int(k): v for k, v in cal['Pi' + rule].items()}   # kernel at |k| = 1..L/2 (symmetric in k <-> L-k)
        Gm = np.zeros((L, L))
        for k in range(1, L):                                    # k = 0 dropped: mean-zero (fixed-mean lapse)
            Gm += np.cos(2 * np.pi * k * (x[:, None] - x[None, :]) / L) / Pi[min(k, L - k)]
        Gm /= L * LT ** 2
        for s in ('0.03', '0.02', '0.01'):
            q = np.array(cal['C2'][rule][s])                     # calibrated charge profile at this strength
            Delta = lambda tag: res[f'{rule}:{tag}']['Delta']     # relaxed minus fixed-N energy, per run
            EN = {d: Delta(f'pair{s}_{d}') - 2 * Delta(f'single{s}') for d in range(4, 17)}
            Ep = {d: float(-q @ Gm @ np.roll(q, d)) for d in range(4, 17)}
            relE = {d: EN[d] / Ep[d] - 1 for d in EN}
            relF = {d: (EN[d + 1] - EN[d]) / (Ep[d + 1] - Ep[d]) - 1 for d in range(4, 16)}
            frozen = max(abs(Ep[d] / cal['pred'][rule][s]['E_pred'][str(d)] - 1) for d in Ep)
            out[f'{rule}{s}'] = dict(worst_rel_E=max(map(abs, relE.values())), worst_rel_F=max(map(abs, relF.values())),
                                     attractive_all_d=all(EN[d + 1] - EN[d] > 0 for d in range(4, 16)),
                                     vs_frozen_forecast=frozen)
    return out


def gc95():
    """Return per-pair ratios, the axis exponent and the passive-charge reading."""
    cal = json.loads((D95 / 'calibration.json').read_text())
    grad = json.loads((D95 / 'gradcheck.json').read_text())
    passive = {h: grad[h]['g0.0001']['over_Q0'] for h in grad}       # Q_passive / Q_active, per lattice spacing
    rows = {}
    for tag, f in cal['forecasts'].items():
        m = json.loads((D95 / 'records' / f'{tag}.json').read_text())
        F = m['raw']['on_0.005'] - m['raw']['off_0.005']             # fields on minus off: the N-mediated pull
        r = F / f['F_pred']
        rows[tag] = dict(ray=f['ray'], kappa=f['kappa_factor'], h=f['h'], d=f['d'], F=F, F_pred=f['F_pred'],
                         ratio=r, ratio_passive=r / passive[str(f['h'])])
    ax = sorted((r['d'], r['F']) for t, r in rows.items() if r['ray'] == 'axis' and r['kappa'] == 1.0 and r['h'] == 0.2)
    slope = float(np.polyfit(np.log([d for d, _ in ax]), np.log([F for _, F in ax]), 1)[0])
    main = [r for r in rows.values() if r['h'] == 0.2]
    far = [r for r in main if r['d'] >= 8]
    return dict(rows=rows, axis_exponent=slope, passive_over_active=passive,
                ratio_range_h02=[min(r['ratio'] for r in main), max(r['ratio'] for r in main)],
                ratio_mean_h02=float(np.mean([r['ratio'] for r in main])),
                passive_ratio_range_d_ge_8=[min(r['ratio_passive'] for r in far), max(r['ratio_passive'] for r in far)],
                attractive_all=all(r['F'] > 0 for r in rows.values()))


def compare(got, exp, path='', tol=1e-9):
    bad = []
    if isinstance(exp, dict):
        for k in exp:
            bad += compare(got.get(k) if isinstance(got, dict) else None, exp[k], f'{path}/{k}', tol)
    elif isinstance(exp, list):
        for i, e in enumerate(exp):
            bad += compare(got[i] if got is not None and i < len(got) else None, e, f'{path}[{i}]', tol)
    elif isinstance(exp, bool) or isinstance(exp, str):
        bad += [] if got == exp else [f'{path}: got {got}, expected {exp}']
    else:
        ok = got is not None and abs(got - exp) <= tol * max(1.0, abs(exp))
        bad += [] if ok else [f'{path}: got {got}, expected {exp}']
    return bad


def main():
    a, b = gc92(), gc95()
    print('GC92  held-out planar forecast vs exact relaxation (worst over d; no fitted parameter)')
    print('      rule  strength  energy   force    attractive at every d')
    for k, v in a.items():
        print(f'      {k[0]}     {k[1:]:>6}   {v["worst_rel_E"]:6.2%}   {v["worst_rel_F"]:6.2%}   {v["attractive_all_d"]}')
    print(f'      reconstructed forecast vs frozen forecast: <= {max(v["vs_frozen_forecast"] for v in a.values()):.1e} (relative)')
    print()
    print('GC95  two rest knots: measured pull / frozen active-charge forecast')
    print('      pair         h     d       ratio    ratio / (Q_pass/Q_act)  [second column is post hoc]')
    for t, r in sorted(b['rows'].items(), key=lambda x: (x[1]['h'] != 0.2, x[1]['ray'], -x[1]['kappa'], x[1]['d'])):
        print(f'      {t:<11} {r["h"]:<5} {r["d"]:6.2f}  {r["ratio"]:.4f}   {r["ratio_passive"]:.4f}')
    print(f'      axis exponent (kappa_0, h 0.2): {b["axis_exponent"]:.4f}')
    sc = json.loads((D95 / 'scored_results.json').read_text())
    print(f'      mean ratio at h 0.2: {b["ratio_mean_h02"]:.4f}. Registered scores (archived): amplitude P3 '
          f'{"pass" if sc["P3"] else "FAIL"}; mean F/F_monopole {sc["P5"]["mean_R"]:.4f} (P5a {"pass" if sc["P5"]["P5a"] else "FAIL"}); '
          f'exponent P5b {"pass" if sc["P5"]["P5b"] else "FAIL"}; attraction P4 {"pass" if sc["P4"] else "FAIL"}')
    print(f'      Q_pass/Q_act: ' + ', '.join(f'h {h}: {v:.4f}' for h, v in b['passive_over_active'].items()))
    lo, hi = b['passive_ratio_range_d_ge_8']
    print(f'      post hoc passive reading at d >= 8: {lo:.4f} to {hi:.4f}')
    # cross-check against the numbers archived in Model-Gc (its own recompute and scorer outputs)
    arc92 = json.loads((D92 / 'recompute.json').read_text())
    x92 = max(max(abs(a[k]['worst_rel_E'] - v['maxrelE']), abs(a[k]['worst_rel_F'] - v['maxrelF'])) for k, v in arc92.items())
    x95 = max(abs(b['rows'][t]['ratio'] - r['ratio']) for t, r in sc['rows'].items())
    print(f'\nArchive cross-check: GC92 worst misses differ from Model-Gc recompute by {x92:.1e}; '
          f'GC95 ratios differ from Model-Gc scorer by {x95:.1e}')
    got = dict(gc92=a, gc95={k: v for k, v in b.items() if k != 'rows'})
    exp_path = ROOT / 'reproduce' / 'expected.json'
    if '--write-expected' in sys.argv:
        exp_path.write_text(json.dumps(got, indent=1) + '\n'); print('\nwrote', exp_path.relative_to(ROOT)); return 0
    bad = compare(got, json.loads(exp_path.read_text()))
    if max(x92, x95) > 1e-12: bad.append(f'archive cross-check: {x92:.1e}, {x95:.1e} > 1e-12')
    print('\nCHECK', 'PASS: all values match reproduce/expected.json' if not bad else 'FAIL')
    for x in bad: print('  ', x)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
