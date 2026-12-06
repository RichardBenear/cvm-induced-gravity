"""Static-interaction check for the Counted-Vacuum Model (CVM, our construction).

One command:   python reproduce/check_static.py

It RECONSTRUCTS (from committed records; it does not rerun any simulation) four comparisons:

  1. GC92  The frozen, held-out planar force comparison. Two equal static Dirac-Kahler (DK) mass defects in one
           periodic box. The forecast contracts the calibrated defect charges with a mean-zero periodic Green matrix
           built from the archived vacuum kernel Pi(k). It is compared with the energies from exact relaxation of the
           counted lapse N. Both cell-rate rules (G, A); strengths 0.03, 0.02, 0.01; d = 4-16.
  2. GC95  The original amplitude residual for two rest Skyrme knots in the DK vacuum: measured pull / frozen
           active-charge forecast (about 0.956, i.e. the registered 4.4% miss), the axis exponent (about -2.007), and
           the post hoc passive-charge reading (measured / forecast / (Q_passive / Q_active)).
  3. GC96  The second prospective test: the force ratio between a squeezed and a stretched knot, against the ratio
           forecast from single-body charges and committed before the pair runs; and the active-passive gap against h.
  4. GC123 The prospective absolute-amplitude test: two relaxed knots at a new spacing h = 0.12, measured pull against
           F_pred = (Q_passive/Q_active) F_active, frozen before the pair runs, and against the active-only forecast.

The numbers it prints are compared with reproduce/expected.json; the exit code is non-zero on any mismatch.
Only numpy is needed. No code from the Model-Gc repository is imported.
"""
import json, math, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D92, D95, D96 = ROOT / 'data' / 'gc92', ROOT / 'data' / 'gc95', ROOT / 'data' / 'gc96'
D123 = ROOT / 'data' / 'gc123'
HS = (0.2, 0.15, 0.12, 0.1)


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


def gc96():
    """Per-body active/passive charges from single-body records; dissimilar-pair force ratio vs the frozen forecast."""
    R = {p.stem: json.loads(p.read_text()) for p in (D96 / 'records').glob('*.json')}
    fc = json.loads((D96 / 'forecast.json').read_text())['forecasts']
    body = {}
    for h in HS:
        for b in 'rcd':                                       # relaxed, compressed (squeezed), dilated (stretched)
            r = R[f'single_h{h:g}_{b}']; F = r['F']
            Qp = (F['-0.0001_0.005'] - F['0.0001_0.005']) / 2e-4   # passive charge: response to a lapse gradient
            body[f'{h:g}_{b}'] = dict(Qa=r['Q_a'], Qp=Qp, Qp_Qa=Qp / r['Q_a'])
    gap = [1 - body[f'{h:g}_r']['Qp_Qa'] for h in HS]
    p = float(np.polyfit(np.log(HS), np.log(gap), 1)[0])
    pairs = {}
    for h in (0.2, 0.15):
        raw = R[f'pair_h{h:g}']['raw']
        Fl = raw['on_0.005'][0] - raw['off_0.005'][0]; Fu = -(raw['on_0.005'][1] - raw['off_0.005'][1])
        c, d = body[f'{h:g}_c'], body[f'{h:g}_d']
        pairs[f'{h:g}'] = dict(ratio=Fl / Fu, forecast_frozen=fc[str(h)]['ratio_pred'],
                               forecast_rebuilt=c['Qp_Qa'] / d['Qp_Qa'], dev=Fl / Fu / fc[str(h)]['ratio_pred'] - 1)
    return dict(gap_relaxed=gap, gap_exponent=p, pairs=pairs, body=body)


def gc123(tol=0.0075):
    """Absolute pull of a relaxed knot pair at h = 0.12 vs the frozen forecast (Q_p/Q_a) F_aa and vs F_aa alone."""
    s0 = json.loads((D123 / 'records' / 'stage0_h0.12.json').read_text()); F = s0['F']; h = s0['h']
    ratio = (F['-0.0001_0.005'] - F['0.0001_0.005']) / 2e-4 / s0['Q_a']
    fc = json.loads((D123 / 'forecast.json').read_text()); rows = {}
    for j in (42, 33):
        r = json.loads((D123 / 'records' / f'pair_h0.12_j{j}.json').read_text()); raw = r['raw']
        Fm = ((raw['on_0.005'][0] - raw['off_0.005'][0]) - (raw['on_0.005'][1] - raw['off_0.005'][1])) / 2
        E = fc['forecasts'][str(j)]['E']; Faa = (8 * (E[3] - E[1]) - (E[4] - E[0])) / (12 * h)
        rows[str(j)] = dict(d=r['d'], F=Fm, F_over_pred=Fm / (ratio * Faa), F_over_active=Fm / Faa,
                            vs_frozen=abs(ratio * Faa / fc['forecasts'][str(j)]['F_pred'] - 1),
                            within_tol=bool(abs(Fm / (ratio * Faa) - 1) <= tol), active_only_out=bool(abs(Fm / Faa - 1) > tol))
    slope = math.log(rows['42']['F'] / rows['33']['F']) / math.log(rows['42']['d'] / rows['33']['d'])
    return dict(passive_over_active=ratio, rows=rows, slope=slope)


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
    c = gc96()
    print('\nGC96  dissimilar knots (squeezed lower, stretched upper): force ratio F_l/F_u vs forecast frozen from single bodies')
    for h, v in c['pairs'].items():
        print(f'      h {h:<5} measured {v["ratio"]:.6f}  frozen forecast {v["forecast_frozen"]:.6f}  ({v["dev"]:+.4%})'
              f'  rebuilt forecast {v["forecast_rebuilt"]:.6f}')
    print('      active-passive gap (relaxed), h 0.2/0.15/0.12/0.1: ' + ', '.join(f'{g:.4f}' for g in c['gap_relaxed'])
          + f'  -> h^{c["gap_exponent"]:.2f}')
    arc96 = json.loads((D96 / 'recompute.json').read_text())
    x96 = max(abs(c['pairs'][h]['ratio'] - v['ratio']) for h, v in arc96['pairs'].items())
    print(f'      archive cross-check: pair ratios differ from Model-Gc recompute by {x96:.1e}')
    e = gc123()
    print('\nGC123 absolute pull, relaxed knots at a new spacing h = 0.12 (forecast frozen before the pair runs)')
    print(f'      Q_pass/Q_act (isolated knot) {e["passive_over_active"]:.6f}; tolerance 0.75%')
    for j, v in e['rows'].items():
        print(f'      d {v["d"]:5.2f}  F/F_pred {v["F_over_pred"]:.5f} ({v["F_over_pred"] - 1:+.3%}, within: {v["within_tol"]})'
              f'  F/F_active-only {v["F_over_active"]:.5f} (outside: {v["active_only_out"]})')
    print(f'      pull exponent between the two separations: {e["slope"]:.3f}')
    arc123 = json.loads((D123 / 'recompute.json').read_text())
    x123 = max(abs(e['rows'][j]['F_over_pred'] - arc123[j]['F_over_pred']) for j in ('42', '33'))
    x123 = max(x123, max(v['vs_frozen'] for v in e['rows'].values()))
    print(f'      archive cross-check: differs from Model-Gc recompute / frozen forecast by {x123:.1e}')
    got = dict(gc92=a, gc95={k: v for k, v in b.items() if k != 'rows'},
               gc96={k: v for k, v in c.items() if k != 'body'}, gc123=e)
    exp_path = ROOT / 'reproduce' / 'expected.json'
    if '--write-expected' in sys.argv:
        exp_path.write_text(json.dumps(got, indent=1) + '\n'); print('\nwrote', exp_path.relative_to(ROOT)); return 0
    bad = compare(got, json.loads(exp_path.read_text()))
    if max(x92, x95, x96, x123) > 1e-12: bad.append(f'archive cross-check: {x92:.1e}, {x95:.1e}, {x96:.1e}, {x123:.1e} > 1e-12')
    print('\nCHECK', 'PASS: all values match reproduce/expected.json' if not bad else 'FAIL')
    for x in bad: print('  ', x)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
