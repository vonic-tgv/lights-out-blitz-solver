import os, sys

def min_presses(rows, R, C):
    n = R * C
    eqs = []
    for r in range(R):
        for c in range(C):
            mask = 0
            for dr, dc in ((0,0),(-1,0),(1,0),(0,-1),(0,1)):
                rr, cc = r + dr, c + dc
                if 0 <= rr < R and 0 <= cc < C:
                    mask |= 1 << (rr * C + cc)
            if rows[r][c] == '1':
                mask |= 1 << n
            eqs.append(mask)
    where = [-1] * n
    row = 0
    for col in range(n):
        piv = -1
        for i in range(row, n):
            if (eqs[i] >> col) & 1:
                piv = i; break
        if piv == -1:
            continue
        eqs[row], eqs[piv] = eqs[piv], eqs[row]
        where[col] = row
        for i in range(n):
            if i != row and ((eqs[i] >> col) & 1):
                eqs[i] ^= eqs[row]
        row += 1
    coeff_mask = (1 << n) - 1
    for eq in eqs:
        if not (eq & coeff_mask) and ((eq >> n) & 1):
            return -1
    x = 0
    for col in range(n):
        if where[col] != -1 and ((eqs[where[col]] >> n) & 1):
            x |= 1 << col
    basis = []
    for free in range(n):
        if where[free] == -1:
            v = 1 << free
            for col in range(n):
                if where[col] != -1 and ((eqs[where[col]] >> free) & 1):
                    v |= 1 << col
            basis.append(v)
    best = bin(x).count('1')
    if len(basis) <= 24:
        cur, prev = x, 0
        for mask in range(1, 1 << len(basis)):
            gray = mask ^ (mask >> 1)
            changed = gray ^ prev
            cur ^= basis[changed.bit_length() - 1]
            prev = gray
            w = bin(cur).count('1')
            if w < best:
                best = w
    else:
        improved = True
        while improved:
            improved = False
            for v in basis:
                w = bin(x ^ v).count('1')
                if w < best:
                    x ^= v; best = w; improved = True
    return best

def main():
    inp, out = '/input/input.txt', '/output/output.txt'
    if not os.path.exists(inp):
        inp = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
        out = sys.argv[2] if len(sys.argv) > 2 else 'output.txt'
    toks = open(inp).read().split()
    if not toks:
        return
    it = iter(toks); t = int(next(it)); answers = []
    for _ in range(t):
        R, C = int(next(it)), int(next(it))
        rows = [next(it) for _ in range(R)]
        answers.append(str(min_presses(rows, R, C)))
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    open(out, 'w').write('\n'.join(answers) + '\n')

if __name__ == '__main__':
    main()
