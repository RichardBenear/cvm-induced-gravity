"""Figures for the paper, computed from committed records only (data/). Run: python paper/make_figures.py
Writes paper/figures/fig1_planar ... fig6_artefacts (.pdf and .png). Reuses the reconstruction in reproduce/check_static.py."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'reproduce'))
import check_static as C  # noqa: E402

OUT = ROOT / 'paper' / 'figures'; OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.size': 9, 'axes.linewidth': 0.7, 'savefig.dpi': 200})
COL = {'0.03': '#1f4e79', '0.02': '#3a8f5c', '0.01': '#c2702b'}


def planar_series(rule):
    cal = json.loads((C.D92 / 'calibration.json').read_text()); res = json.loads((C.D92 / 'results.json').read_text())['runs']
    L = LT = 32; x = np.arange(L); Pi = {int(k): v for k, v in cal['Pi' + rule].items()}
    Gm = sum(np.cos(2 * np.pi * k * (x[:, None] - x[None, :]) / L) / Pi[min(k, L - k)] for k in range(1, L)) / (L * LT ** 2)
    out = {}
    for s in ('0.03', '0.02', '0.01'):
        q = np.array(cal['C2'][rule][s]); D = lambda t: res[f'{rule}:{t}']['Delta']
        d = np.arange(4, 17); EN = np.array([D(f'pair{s}_{k}') - 2 * D(f'single{s}') for k in d])
        Ep = np.array([-q @ Gm @ np.roll(q, k) for k in d]); out[s] = (d, EN, Ep)
    return out


def fig1():
    fig, ax = plt.subplots(2, 2, figsize=(6.6, 4.4), sharex=True, gridspec_kw=dict(height_ratios=[2, 1]))
    for j, rule in enumerate('GA'):
        for s, (d, EN, Ep) in planar_series(rule).items():
            ax[0, j].plot(d, 1e6 * EN, 'o', ms=3.5, color=COL[s], label=f'exact, strength {s}')
            ax[0, j].plot(d, 1e6 * Ep, '-', lw=0.9, color=COL[s])
            dm = 0.5 * (d[1:] + d[:-1]); F, Fp = np.diff(EN), np.diff(Ep)
            ax[1, j].plot(d, 100 * (EN / Ep - 1), 'o', ms=3, color=COL[s])
            ax[1, j].plot(dm, 100 * (F / Fp - 1), 'x', ms=3.5, color=COL[s])
        ax[0, j].axhline(0, color='k', lw=0.5); ax[0, j].set_title(f'cell-rate rule {rule}')
        ax[1, j].axhline(0, color='k', lw=0.5); ax[1, j].set_xlabel('separation d (planes)')
    ax[0, 0].set_ylabel(r'$E_N$ ($10^{-6}$; lines: frozen forecast)'); ax[1, 0].set_ylabel('miss (%)\n(o energy, x force)')
    ax[0, 0].legend(frameon=False, fontsize=7, loc='lower right')
    fig.tight_layout(); [fig.savefig(OUT / f'fig1_planar.{e}') for e in ('pdf', 'png')]; plt.close(fig)


def fig2():
    b = C.gc95(); rows = [r for r in b['rows'].values() if r['h'] == 0.2]
    sc = json.loads((C.D95 / 'scored_results.json').read_text())['rows']
    sty = {('axis', 1.0): ('o', '#1f4e79', r'axis, $\kappa_0$'), ('face', 1.0): ('s', '#3a8f5c', r'face diagonal, $\kappa_0$'),
           ('axis', 0.5): ('^', '#c2702b', r'axis, $\kappa_0/2$')}
    from matplotlib.ticker import ScalarFormatter, NullFormatter
    fig, ax = plt.subplots(1, 2, figsize=(6.6, 3.0))
    umax = max(r['u_rel'] for t, r in sc.items() if r['h'] == 0.2)
    ax[1].axhspan(0.98 - umax, 1.02 + umax, color='0.88', lw=0, label='registered tolerance')
    for k, (m, c, lab) in sty.items():
        R = sorted((r for r in rows if (r['ray'], r['kappa']) == k), key=lambda r: r['d'])
        d = np.array([r['d'] for r in R]); ax[0].plot(d, [r['F'] for r in R], m, ms=4, color=c, mfc='none', label=lab)
        ax[0].plot(d, [r['F_pred'] for r in R], '-', lw=0.8, color=c)
        ax[1].plot(d, [r['ratio'] for r in R], m, ms=4.5, color=c, mfc='none')
        ax[1].plot(d, [r['ratio_passive'] for r in R], m, ms=3.5, color=c, alpha=0.55)
    ax[0].set_xscale('log'); ax[0].set_yscale('log'); ax[0].set_ylabel('pull F (lines: frozen forecast)')
    ax[0].set_xlabel('separation d'); ax[0].legend(frameon=False, fontsize=7)
    ax[0].set_title(f'axial fit: $F \\propto d^{{{b["axis_exponent"]:.3f}}}$', fontsize=8)
    ax[1].axhline(1, color='k', lw=0.5); ax[1].set_ylabel('measured / forecast'); ax[1].set_xlabel('separation d')
    ax[1].text(0.97, 0.80, 'filled: / (Q$_p$/Q$_a$), post hoc', transform=ax[1].transAxes, fontsize=6.5, ha='right')
    ax[1].text(0.97, 0.12, 'open: frozen forecast (failed)', transform=ax[1].transAxes, fontsize=6.5, ha='right')
    ax[1].legend(frameon=False, fontsize=6.5, loc='upper right')
    for a in ax:
        a.set_xscale('log'); a.xaxis.set_major_formatter(ScalarFormatter()); a.xaxis.set_minor_formatter(NullFormatter())
        a.set_xticks([6, 8, 10, 12, 16, 20])
    fig.tight_layout(); [fig.savefig(OUT / f'fig2_knots.{e}') for e in ('pdf', 'png')]; plt.close(fig)


def fig3():
    c = C.gc96(); H = np.array(C.HS)
    fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.8))
    for i, (h, v) in enumerate(sorted(c['pairs'].items(), key=lambda x: -float(x[0]))):
        ax[0].plot(i, v['forecast_frozen'], '_', ms=18, mew=1.5, color='#1f4e79', label='frozen forecast' if i == 0 else None)
        ax[0].plot(i, v['ratio'], 'o', ms=5, mfc='none', color='#c2702b', label='measured' if i == 0 else None)
        ax[0].annotate(f'{v["dev"]:+.3%}', (i, v['ratio']), textcoords='offset points', xytext=(8, -3), fontsize=7)
    ax[0].axhline(1, color='k', lw=0.5); ax[0].set_xticks([0, 1], ['h = 0.2', 'h = 0.15']); ax[0].set_xlim(-0.5, 1.6)
    ax[0].set_ylabel(r'$F_l/F_u$ (squeezed / stretched)'); ax[0].legend(frameon=False, fontsize=7, loc='lower right')
    for b, (m, col, lab) in {'r': ('o', '#1f4e79', 'relaxed'), 'c': ('s', '#3a8f5c', 'squeezed'), 'd': ('^', '#c2702b', 'stretched')}.items():
        g = [1 - c['body'][f'{h:g}_{b}']['Qp_Qa'] for h in H]
        ax[1].plot(H, g, m, ms=4, mfc='none', color=col, label=lab)
    ax[1].plot(H, c['gap_relaxed'][0] * (H / H[0]) ** 2, 'k--', lw=0.7, label=r'$\propto h^2$')
    ax[1].set_xscale('log'); ax[1].set_yscale('log'); ax[1].set_xlabel('lattice spacing h')
    ax[1].set_ylabel(r'$1 - Q_p/Q_a$'); ax[1].legend(frameon=False, fontsize=7)
    from matplotlib.ticker import ScalarFormatter, NullFormatter
    ax[1].xaxis.set_major_formatter(ScalarFormatter()); ax[1].xaxis.set_minor_formatter(NullFormatter()); ax[1].set_xticks(list(H))
    fig.tight_layout(); [fig.savefig(OUT / f'fig3_ep.{e}') for e in ('pdf', 'png')]; plt.close(fig)


def fig4():
    """Light under two counting rules, from the stored speed and bending records (data/gc98)."""
    D = ROOT / 'data' / 'gc98' / 'records'; J = lambda n: json.loads((D / n).read_text())
    sty = {'R1': ('s', '#c2702b', 'site rule'), 'R2': ('o', '#1f4e79', 'two-cell rule'), 'C': ('+', 'k', 'covariant')}
    fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.6), gridspec_kw=dict(width_ratios=[1, 1.4]))
    for i, (r, (m, col, lab)) in enumerate(sty.items()):
        k = [J(f'speed_h{h:g}_{r}.json')['k'] for h in (0.25, 0.125)]
        ax[0].plot([i - 0.1, i + 0.1], k, m, color=col, mfc='none', ms=6)
        b = [6, 8, 10]; ax[1].plot(b, [J(f'bend_h0.125_{r}_b{x}.json')['ratio'] for x in b], m + '-', color=col, mfc='none',
                                   ms=6, lw=0.8, label=lab)
    for y in (2, 3): ax[0].axhline(y, color='0.7', lw=0.5); ax[1].axhline(y, color='0.7', lw=0.5)
    ax[0].set_xticks([0, 1, 2], [v[2] for v in sty.values()], fontsize=7); ax[0].set_ylabel(r'speed exponent ($c \propto N^k$)')
    ax[0].set_title('left: h = 0.25, right: h = 0.125', fontsize=7)
    ax[1].set_xlabel('impact parameter b'); ax[1].set_ylabel('bending / Newtonian'); ax[1].legend(frameon=False, fontsize=7)
    fig.tight_layout(); [fig.savefig(OUT / f'fig4_light.{e}') for e in ('pdf', 'png')]; plt.close(fig)


def fig5():
    """Extension: tensor speeds and the one-G ratio, read from the scored outputs of the tensor studies (data/tensor)."""
    D = ROOT / 'data' / 'tensor'; J = lambda n: json.loads((D / f'gc{n}_results.json').read_text())
    a108, a111, a112, s118, s119 = J(108), J(111), J(112), J(118), J(119)
    mu = [0.4, 0.2, 0.1, 0.05]
    dev = {k: [a108['P2']['dev'][m][k] for m in ('0.4', '0.2', '0.1')] + [a111['P2']['dev'][k]] for k in ('111_x', '110_p', '110_x')}
    fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.8))
    for k, m in zip(dev, 'os^'):
        ax[0].plot(mu, dev[k], m + '-', ms=4, lw=0.7, mfc='none', color='#1f4e79', label=f'DK + Hodge bosons, [{k[:3]}] {k[4:]}')
    sp = {'PV, STr M$^6$=0': (s119['designs']['M6']['speeds'], 'D'), 'PV, STr M$^4$ln M$^2$=0': (s119['designs']['M4ln']['speeds'], '*')}
    for lab, (v, m) in sp.items():
        ax[0].plot([0.1] * 3, [max(abs(1 - x), 1e-5) for x in v.values()], m, ms=5, color='#c2702b', mfc='none', label='spinor ' + lab)
    ax[0].set_xscale('log'); ax[0].set_yscale('log'); ax[0].set_xlabel(r'lightest mass $\mu$'); ax[0].set_ylabel(r'$|1 - c|$')
    ax[0].legend(frameon=False, fontsize=5.5, loc='lower right')
    g = [a108['P4']['ratio'][m] for m in ('0.4', '0.2', '0.1')] + [a111['P3']['oneG']]
    ax[1].plot(mu, g, 'o-', ms=4, lw=0.7, mfc='none', color='#1f4e79', label='DK + Hodge bosons, finite q')
    ax[1].plot([0.05], [a112['P1']['oneG']], 'o', ms=4, color='#1f4e79', label=r'same, $q \to 0$')
    pts = [(s118['P4']['A'], 'P', 'spinor PV (STr $M^{0,2,4}$=0)'), (s119['designs']['M6']['oneG'], 'D', 'spinor PV, STr $M^6$=0'),
           (s119['designs']['M4ln']['oneG'], '*', 'spinor PV, STr $M^4$ln$M^2$=0')]
    for v, m, lab in pts:
        ax[1].plot([0.1], [v], m, ms=5, mfc='none', color='#c2702b', label=lab)
    u = s119['designs']['M4ln']; ratio = u['Pi0'] / (u['F0'] * 0.01 ** 2)
    ax[1].annotate(f'uniform term = {ratio:.0f}x the\ngradient term at q = 0.01', (0.1, u['oneG']), xytext=(0.16, 0.242),
                   fontsize=6, arrowprops=dict(arrowstyle='-', lw=0.5))
    ax[1].axhline(0.25, color='k', lw=0.5); ax[1].set_xscale('log'); ax[1].set_xlabel(r'lightest mass $\mu$')
    ax[1].set_ylabel(r'$2K_+/K_N$ (GR: 1/4)'); ax[1].legend(frameon=False, fontsize=5.5, loc='lower left')
    for a in ax:
        from matplotlib.ticker import ScalarFormatter, NullFormatter
        a.xaxis.set_major_formatter(ScalarFormatter()); a.xaxis.set_minor_formatter(NullFormatter()); a.set_xticks(mu)
    fig.tight_layout(); [fig.savefig(OUT / f'fig5_tensor.{e}') for e in ('pdf', 'png')]; plt.close(fig)
    return ratio


def fig6():
    """Extension (v2): finite-spacing lattice terms against the mass scale s, and random against regular substrates.
    Read from the scored outputs of GC124 (data/tensor) and GC128-GC133 (data/metric)."""
    T, M = ROOT / 'data' / 'tensor', ROOT / 'data' / 'metric'; J = lambda p: json.loads(p.read_text())
    a = J(T / 'gc124_results.json')['A']['designs']['A']
    mg = [a['s=1 GC118']['mg_over_mu'], a['s=1/sqrt2 L24']['mg_over_mu'], a['s=1/2 L28']['mg_over_mu']]
    g131 = J(M / 'gc131_results.json')['r']
    rot = [0.5 * (g131[f'{k}_zx'] + g131[f'{k}_xy']) for k in ('s1.0000', 's0.7071', 's0.5000')]
    g132 = J(M / 'gc132_results.json')['measures']
    rho = [g132['1.0']['rho_g'], g132['0.5']['rho_g']]
    grow = [max(abs(v[1]) for v in g132[k]['speeds']['S']['v']) for k in ('1.0', '0.5')]
    s3, s2 = np.array([1, 2 ** -0.5, 0.5]), np.array([1, 0.5])
    fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.9))
    ax[0].plot(s3, np.array(mg) / mg[0], 'o-', ms=4, lw=0.8, mfc='none', color='#1f4e79', label=r'raw graviton mass $m_g/\mu$ (GC124)')
    ax[0].plot(s3, rot, 's-', ms=4, lw=0.8, mfc='none', color='#3a8f5c', label='frame-rotation term / tensor (GC131)')
    ax[0].plot(s2, np.array(rho) / rho[0], '^-', ms=4.5, lw=0.8, mfc='none', color='#c2702b', label=r'relabelling residual $\rho_g$ (GC132)')
    ax[0].plot(s2, np.array(grow) / grow[0], 'v-', ms=4.5, lw=0.8, mfc='none', color='#8c3b8c', label='constraint-sector growth rate (GC132)')
    ss = np.array([0.5, 1])
    for k, ls in ((1, ':'), (2, '--')):
        ax[0].plot(ss, ss ** k, 'k' + ls, lw=0.6); ax[0].text(0.52, 0.5 ** k * 1.05, f'$s^{k}$', fontsize=7)
    ax[0].set_xscale('log'); ax[0].set_yscale('log'); ax[0].set_xlabel('mass scale s (masses x lattice spacing)')
    ax[0].set_ylabel('value / value at s = 1'); ax[0].legend(frameon=False, fontsize=5.6, loc='lower right')
    from matplotlib.ticker import ScalarFormatter, NullFormatter
    ax[0].xaxis.set_major_formatter(ScalarFormatter()); ax[0].xaxis.set_minor_formatter(NullFormatter())
    ax[0].set_xticks([0.5, 0.71, 1])
    g128 = J(M / 'gc128_stage2_scores.json')['scores']; d = J(M / 'gc133D_results.json')['table']; e = J(M / 'gc133E_results.json')
    rows = [('2D Euclidean\nclock vs space\n(GC128)', g128['G2']['values'][0]['mean'], g128['G2']['values'][0]['sem'], g128['Q2']['KR0']),
            ('3D Euclidean\nuniform shear\n(GC133 D)', d['10|off']['mean'], d['10|off']['sem'], d['10|off']['K_R_L']),
            ('4D Euclidean\nuniform shear\n(GC133 E)', e['mean'], e['sem'], e['K_R_L4'])]
    for i, (lab, m, se, kr) in enumerate(rows):
        ax[1].plot(i - 0.12, 1, 's', ms=6, color='0.35', mfc='none', label='regular lattice' if i == 0 else None)
        ax[1].errorbar(i + 0.12, m / kr, yerr=se / kr, fmt='o', ms=5, color='#c2702b', capsize=2, label='random substrate' if i == 0 else None)
    ax[1].axhline(0, color='k', lw=0.5); ax[1].set_xticks(range(3), [r[0] for r in rows], fontsize=6.5); ax[1].set_xlim(-0.6, 2.6)
    ax[1].set_ylabel('vacuum cost / regular-lattice value'); ax[1].legend(frameon=False, fontsize=6.5, loc='center right')
    fig.tight_layout(); [fig.savefig(OUT / f'fig6_artefacts.{ext}') for ext in ('pdf', 'png')]; plt.close(fig)


if __name__ == '__main__':
    fig1(); fig2(); fig3(); fig4(); print('uniform/gradient', fig5()); fig6(); print('wrote', *sorted(p.name for p in OUT.iterdir()))
