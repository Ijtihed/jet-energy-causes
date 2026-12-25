"""Puts parton lists back on the right events. A small copy of the method that an AI agent found for the public Herwig multijet files.

python -m jetscope.restore_label        made-up events, damaged like the real files, restored, wrong pairs counted

The damage: a production job reads events in order and throws many of them away. Event number p that is kept was made from input event q(p) > p,
but the file stores the partons of input event p next to it. The right partons are still in the file as long as q(p) is below the length of the job.
The repair: q(p) can only grow, by an unknown step each time. Angles between partons and jets say how well event p fits record q. The most
probable path through all (p, q) is a standard hidden Markov model. Parton momentum is not used, so it is left as a check.
"""
import numpy as np

EDGES = np.r_[np.linspace(0, 0.5, 11), 1, 1.5, 2, 99]


def distance(partons, jets):
    """[records, partons, 2] and [events, jets, 2] (eta, phi) to [events, records]: mean distance of the partons to their nearest jet"""
    d = partons[None, :, :, None] - jets[:, None, None]
    d[..., 1] = (d[..., 1] + np.pi) % (2 * np.pi) - np.pi
    return np.hypot(d[..., 0], d[..., 1]).min(3).mean(2)


def learn(partons, jets):
    """Probability of a distance for right pairs over wrong pairs, from a sample in which the pairs are known (here: made-up, for the real files: Pythia)."""
    d = distance(partons, jets)
    right = np.diag_indices(len(d))
    wrong = ~np.eye(len(d), dtype=bool)
    a, b = np.histogram(d[right], EDGES)[0] + 0.5, np.histogram(d[wrong], EDGES)[0] + 0.5
    return (a / a.sum()) / (b / b.sum())


def restore(partons, jets, ratio, step):
    """For each event the most probable record and its probability. step: mean growth of q from one event to the next."""
    N, stop = len(partons), 1 / step
    fit = ratio[np.clip(np.digitize(distance(partons, jets), EDGES) - 1, 0, len(ratio) - 1)]
    gap = np.subtract.outer(np.arange(N), np.arange(N))                              # q' - q
    move = np.where(gap > 0, stop * (1 - stop) ** np.maximum(gap - 1, 0), 0).T        # [q, q'], what is missing to 1 has left the job
    leave = 1 - move.sum(1)
    here, gone = stop * (1 - stop) ** np.arange(N), (1 - stop) ** N
    F, G = np.zeros((N, N)), np.zeros(N)
    for p in range(N):                                                               # forward
        x = here * fit[p]
        s = x.sum() + gone
        F[p], G[p] = x / s, gone / s
        here, gone = F[p] @ move, G[p] + F[p] @ leave
    back, last, out = np.ones(N), 1.0, np.zeros((N, N))
    for p in range(N - 1, -1, -1):                                                   # backward
        z = F[p] @ back + G[p] * last
        out[p] = F[p] * back / z
        x = move @ (fit[p] * back) + leave * last
        s = max(x.max(), last)
        back, last = x / s, last / s
    return out.argmax(1), out.max(1)


def made_up(rng, n, partons=3, jets=4):
    """n events: parton directions, and jets near them. One parton in eight has no jet, one jet comes from elsewhere."""
    a = np.stack([rng.normal(0, 1.5, (n, partons)), rng.uniform(-np.pi, np.pi, (n, partons))], 2)
    b = np.stack([rng.normal(0, 1.5, (n, jets)), rng.uniform(-np.pi, np.pi, (n, jets))], 2)
    keep = rng.random((n, partons)) > 1 / 8
    b[:, :partons] = np.where(keep[..., None], a + rng.normal(0, 0.06, a.shape), b[:, :partons])
    return a, b


def trial(seed=1, n=400, step=3.3):
    """Damages one made-up job and restores it. Returns events, restored events, wrong pairs among them, share that would be right without the repair."""
    rng = np.random.default_rng(seed)
    partons, jets = made_up(rng, n)
    ratio = learn(*made_up(rng, 1000))
    q = np.cumsum(rng.geometric(1 / step, n)) - 1
    q = q[q < n]                                                                     # later events of the job: their record is not in the file
    more = made_up(rng, n - len(q))[1]
    best, sure = restore(partons, np.concatenate([jets[q], more]), ratio, step)
    use = sure > 0.5
    truth = np.r_[q, np.full(n - len(q), -1)]
    return n, use.sum(), (best[use] != truth[use]).sum(), (truth == np.arange(n)).mean()


if __name__ == "__main__":
    r = np.array([trial(s) for s in range(1, 11)])
    print(f"ten made-up jobs, {int(r[:, 0].sum())} events. Partons on the right event as stored: {r[:, 3].mean():.1%}")
    print(f"restored: {int(r[:, 1].sum())} events ({r[:, 1].sum() / r[:, 0].sum():.0%}), of these on the wrong event: {int(r[:, 2].sum())} ({r[:, 2].sum() / r[:, 1].sum():.1%})")
