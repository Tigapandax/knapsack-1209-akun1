import os
from bisect import bisect_right

def frontier(items, W):
    fw, fv = [0], [0]
    for w, v in items:
        k = bisect_right(fw, W - w)
        nw, nv, i, j, best = [], [], 0, 0, -1
        nf = len(fw)
        while i < nf or j < k:
            if j >= k or (i < nf and fw[i] <= fw[j] + w):
                x, y = fw[i], fv[i]; i += 1
            else:
                x, y = fw[j] + w, fv[j] + v; j += 1
            if y > best:
                nw.append(x); nv.append(y); best = y
        fw, fv = nw, nv
    return fv[-1]

def peg(items, W):
    it = sorted(items, key=lambda t: t[1] / t[0], reverse=True)
    for i in range(len(it) - 1):
        a, b = it[i], it[i + 1]
        if a[1] * b[0] < b[1] * a[0]:
            from fractions import Fraction
            it = sorted(items, key=lambda t: Fraction(t[1], t[0]), reverse=True)
            break
    Wb = Vb = 0
    b = -1
    for i, (w, v) in enumerate(it):
        if Wb + w > W:
            b = i; break
        Wb += w; Vb += v
    if b < 0: return None
    wb, vb = it[b]
    UBn = Vb * wb + (W - Wb) * vb
    lb = Vb
    room = W - Wb
    for w, v in it[b:]:
        if w <= room:
            room -= w; lb += v
    best1 = max(v for w, v in it)
    if best1 > lb: lb = best1
    LBn = lb * wb
    core, pv, pw = [], 0, 0
    for i, (w, v) in enumerate(it):
        rc = v * wb - w * vb
        if i < b and UBn - rc <= LBn:
            pv += v; pw += w
        elif i > b and UBn + rc < LBn:
            pass
        else:
            core.append((w, v))
    return pv, core, W - pw

def cap_copies(items, W):
    if W <= 200000:
        buckets = [[] for _ in range(W + 1)]
        for w, v in items:
            buckets[w].append(v)
        out = []
        for w in range(1, W + 1):
            lst = buckets[w]
            if lst:
                cap = W // w
                if len(lst) > cap:
                    lst.sort(reverse=True)
                    lst = lst[:cap]
                out += [(w, v) for v in lst]
        return out
    d = {}
    for w, v in items:
        d.setdefault(w, []).append(v)
    out = []
    for w, lst in d.items():
        cap = W // w
        if len(lst) > cap:
            lst.sort(reverse=True)
            lst = lst[:cap]
        out += [(w, v) for v in lst]
    return out

def swar_cap(items, W, V):
    L = max(16, V.bit_length() + 2)
    n = W + 1
    R = ((1 << (L * n)) - 1) // ((1 << L) - 1)
    G = R << (L - 1)
    M = (1 << (L * n)) - 1
    dp = 0
    cache = {}
    for w, v in items:
        e = cache.get(w)
        if e is None:
            e = cache[w] = (w * L, M ^ ((1 << (w * L)) - 1))
        c = ((dp << e[0]) + v * R) & e[1]
        s = ((dp | G) - c) & G
        m = (s - (s >> (L - 1))) | G
        dp = (dp & m) | (c & ~m)
    return (dp >> (W * L)) & ((1 << L) - 1)

def swar_val(items, W, V):
    maxw = max(w for w, v in items)
    INF = W + 1
    L = ((INF + maxw).bit_length() + 8) // 8 * 8
    n = V + 1
    R = ((1 << (L * n)) - 1) // ((1 << L) - 1)
    G = R << (L - 1)
    M = (1 << (L * n)) - 1
    dp = INF * R - INF
    cache = {}
    for w, v in items:
        e = cache.get(v)
        if e is None:
            e = cache[v] = v * L
        c = ((dp << e) + w * R) & M
        s = ((dp | G) - c) & G
        m = (s - (s >> (L - 1))) | G
        dp = (c & m) | (dp & ~m)
    b = L // 8
    bts = dp.to_bytes(b * n, 'little')
    for v in range(V, -1, -1):
        if int.from_bytes(bts[v * b:(v + 1) * b], 'little') <= W: return v
    return 0

def solve(ws, vs, W):
    if W == 0 or not ws: return 0
    if sum(ws) <= W: return sum(vs)
    it = [(w, v) for w, v in zip(ws, vs) if w <= W and v > 0]
    if not it: return 0
    sv = sum(v for w, v in it)
    if sum(w for w, v in it) <= W: return sv
    n = len(it)
    if n <= 30: return frontier(it, W)
    pg = peg(it, W) if n <= 5000 else None
    if pg is not None:
        pv, core, Wc = pg
        if len(core) < n:
            if not core: return pv
            csv = sum(v for w, v in core)
            if len(core) <= 60: return pv + frontier(core, Wc)
            if Wc <= csv and Wc <= 2000000:
                if len(core) > 600: core = cap_copies(core, Wc)
                return pv + swar_cap(core, Wc, csv)
            if csv <= 2000000: return pv + swar_val(core, Wc, csv)
            return pv + frontier(core, Wc)
    if W <= sv and W <= 2000000:
        if n > 600: it = cap_copies(it, W)
        return swar_cap(it, W, sv)
    if sv <= 2000000: return swar_val(it, W, sv)
    return frontier(it, W)

def main():
    I, O = '/input', '/output'
    if not os.path.isdir(I): I, O = 'input', 'output'
    f = os.listdir(I)[0]
    nums = list(map(int, open(I + '/' + f, 'rb').read().split()))
    p = 1
    out = []
    for _ in range(nums[0]):
        N, W = nums[p], nums[p + 1]; p += 2
        out.append(str(solve(nums[p:p + 2 * N:2], nums[p + 1:p + 2 * N:2], W)))
        p += 2 * N
    open(O + '/' + f[:-3] + '.out', 'wb').write(('\n'.join(out) + '\n').encode())

main()
