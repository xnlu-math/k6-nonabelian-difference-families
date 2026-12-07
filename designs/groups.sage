# groups.sage -- the groups of the paper, in the notation of the paper (SageMath).
#
# A group object G has
#   G.elements()      list of all elements (tuples)
#   G.mul(g, h), G.inv(g), G.one
#   G.parse(s)        element from its printed form, e.g. '(3,1+2L,1)', '(0;120)', '(2100,4)'
#   G.fmt(g)          printed form of an element
#   G.apply(f, g)     image of g under a map written as in the paper, e.g. '(c,-x,a)', '(v^3,3*a)', '(-t;xyz)'
# and make_group(line) builds G from the 'group' line of a data file.

import re


def _field(spec):
    """'F7' -> (7, None, None); 'F25[L^2+L+1]' -> (25, GF(25), generator)"""
    m = re.fullmatch(r'F(\d+)(?:\[(\w)\^(\d)(.*)\])?', spec)
    q = Integer(m.group(1))
    if m.group(2) is None:
        return q, None, None
    name = m.group(2)
    p, e = q.factor()[0]
    R = PolynomialRing(GF(p), name)
    F = GF(q, name, modulus=R(name + '^' + m.group(3) + m.group(4)))
    return q, F, F.gen()


def _field_elt(s, F, gen, name):
    """'3+2L' -> 3 + 2*L in F (a field F_p(gen) of degree 2)"""
    s = s.replace(' ', '')
    val = F(0)
    for term in s.replace('-', '+-').split('+'):
        if not term:
            continue
        if term.endswith(name):
            c = term[:-len(name)]
            val += (Integer(c) if c not in ('', '-') else (1 if c == '' else -1)) * gen
        else:
            val += Integer(term)
    return val


def _field_fmt(x, F, gen, name):
    a, b = [Integer(t) for t in x.polynomial().padded_list(2)]
    if b == 0:
        return str(a)
    tb = name if b == 1 else '%d%s' % (b, name)
    return tb if a == 0 else '%d+%s' % (a, tb)


def _split_top(s):
    """'(a,b;c)' -> (['a','b'], ['c'] or None)"""
    s = s.strip()[1:-1]
    left, right = (s.split(';', 1) + [None])[:2]
    return [t.strip() for t in left.split(',')], ([right.strip()] if right is not None else None)


def _heis_mul(h, k):
    return ((h[0] + k[0]) % 3, (h[1] + k[1]) % 3, (h[2] + k[2] + h[0] * k[1]) % 3)


def _heis_inv(h):
    return ((-h[0]) % 3, (-h[1]) % 3, (-h[2] + h[0] * h[1]) % 3)


class Group:
    def elements(self):
        return self._elements

    def index(self):
        if not hasattr(self, '_index'):
            self._index = {g: i for i, g in enumerate(self._elements)}
        return self._index

    def order(self):
        return len(self._elements)


class SemidirectZ3(Group):
    """A x (R : Z3), R = F_q (or F7 x F31), a generator of Z3 acting on R by multiplication with w.
    Elements (c_1, ..., c_r, x, a) or, for R = F7 x F31, (x1, x2, a)."""

    def __init__(self, Amods, Rspec, wspec):
        self.Amods = Amods
        if 'x' in Rspec:                                    # R = F7xF31
            self.R = [Integer(t[1:]) for t in Rspec.split('x')]
            self.w = [Integer(t) for t in wspec.strip('()').split(',')]
            self.F = None
            self.vars = ['x1', 'x2', 'a']
            self.one = (Integer(0), Integer(0), Integer(0))
        else:
            q, F, gen = _field(Rspec)
            self.q, self.F, self.gen = q, F, gen
            self.gname = str(gen) if gen is not None else None
            self.w = _field_elt(wspec, F, gen, self.gname) if F is not None else Integer(wspec) % q
            if not Amods:
                self.vars = ['x', 'a']
            elif len(Amods) == 1:
                self.vars = ['c', 'x', 'a']
            else:
                self.vars = ['c', 'u', 'v'][:len(Amods)] + ['x', 'a']
            self.one = tuple([Integer(0)] * len(Amods)) + (self._rzero(), Integer(0))
        self._elements = self._enumerate()

    def _rzero(self):
        return self.F(0) if self.F is not None else 0

    def _rlist(self):
        if isinstance(self.w, list):
            return [(x1, x2) for x1 in range(self.R[0]) for x2 in range(self.R[1])]
        return list(self.F) if self.F is not None else list(range(self.q))

    def _enumerate(self):
        from itertools import product
        out = []
        for cs in product(*[range(m) for m in self.Amods]):
            for x in self._rlist():
                for a in range(3):
                    out.append(tuple(cs) + (tuple(x) if isinstance(x, tuple) else (x,)) + (a,))
        return [tuple(Integer(t) if isinstance(t, int) else t for t in g) for g in out]

    def _wpow(self, a):
        if isinstance(self.w, list):
            return [pow(self.w[k], a, self.R[k]) for k in range(2)]
        return self.w ** a if self.F is not None else pow(self.w, a, self.q)

    def mul(self, g, h):
        a, b = g[-1], h[-1]
        if isinstance(self.w, list):
            wa = self._wpow(a)
            return ((g[0] + wa[0] * h[0]) % self.R[0], (g[1] + wa[1] * h[1]) % self.R[1], (a + b) % 3)
        r = len(self.Amods)
        cs = tuple((g[k] + h[k]) % self.Amods[k] for k in range(r))
        x = g[r] + self._wpow(a) * h[r]
        if self.F is None:
            x = x % self.q
        return cs + (x, (a + b) % 3)

    def inv(self, g):
        a = g[-1]
        if isinstance(self.w, list):
            wa = self._wpow((-a) % 3)
            return ((-wa[0] * g[0]) % self.R[0], (-wa[1] * g[1]) % self.R[1], (-a) % 3)
        r = len(self.Amods)
        cs = tuple((-g[k]) % self.Amods[k] for k in range(r))
        x = -self._wpow((-a) % 3) * g[r]
        if self.F is None:
            x = x % self.q
        return cs + (x, (-a) % 3)

    def parse(self, s):
        comps, _ = _split_top(s)
        if isinstance(self.w, list):
            return tuple(Integer(t) % m for t, m in zip(comps, self.R + [3]))
        r = len(self.Amods)
        cs = tuple(Integer(comps[k]) % self.Amods[k] for k in range(r))
        x = (_field_elt(comps[r], self.F, self.gen, self.gname) if self.F is not None else Integer(comps[r]) % self.q)
        return cs + (x, Integer(comps[r + 1]) % 3)

    def fmt(self, g):
        if isinstance(self.w, list) or self.F is None:
            return '(' + ','.join(str(t) for t in g) + ')'
        r = len(self.Amods)
        return '(' + ','.join([str(t) for t in g[:r]] + [_field_fmt(g[r], self.F, self.gen, self.gname), str(g[r + 1])]) + ')'

    def apply(self, f, g):
        comps, _ = _split_top(f)
        loc = dict(zip(self.vars, g))
        loc['w'] = self.w if not isinstance(self.w, list) else None
        if self.F is not None:
            loc[self.gname] = self.gen
        vals = [sage_eval(c, locals=loc) for c in comps]
        if isinstance(self.w, list):
            return tuple(Integer(v) % m for v, m in zip(vals, self.R + [3]))
        r = len(self.Amods)
        cs = tuple(Integer(vals[k]) % self.Amods[k] for k in range(r))
        x = self.F(vals[r]) if self.F is not None else Integer(vals[r]) % self.q
        return cs + (x, Integer(vals[r + 1]) % 3)


class HeisProduct(Group):
    """Z_m x Heis (elements (t;xyz)) or Z_m x Heis x Z_3 (elements (i;xyzu))."""

    def __init__(self, m, extra3):
        self.m, self.extra3 = m, extra3
        k = 4 if extra3 else 3
        self.one = (Integer(0),) + tuple([Integer(0)] * k)
        from itertools import product
        self._elements = [(Integer(t),) + tuple(Integer(d) for d in ds) for t in range(m) for ds in product(range(3), repeat=k)]
        self.first = 'i' if extra3 else 't'
        self.word = 'xyzu' if extra3 else 'xyz'

    def mul(self, g, h):
        hz = _heis_mul(g[1:4], h[1:4])
        rest = ((g[4] + h[4]) % 3,) if self.extra3 else ()
        return ((g[0] + h[0]) % self.m,) + hz + rest

    def inv(self, g):
        rest = ((-g[4]) % 3,) if self.extra3 else ()
        return ((-g[0]) % self.m,) + _heis_inv(g[1:4]) + rest

    def parse(self, s):
        left, right = _split_top(s)
        return (Integer(left[0]) % self.m,) + tuple(Integer(d) for d in right[0])

    def fmt(self, g):
        return '(%d;%s)' % (g[0], ''.join(str(d) for d in g[1:]))

    def apply(self, f, g):
        left, right = _split_top(f)
        assert right == [self.word]
        return (Integer(sage_eval(left[0], locals={self.first: g[0]})) % self.m,) + tuple(g[1:])


class F81Z5(Group):
    """F81 : Z5, (v,a)(w,b) = (v + t^a w, a + b), F81 = F3(t), t^4+t^3+t^2+t+1 = 0."""

    def __init__(self):
        R = PolynomialRing(GF(3), 't')
        self.F = GF(81, 't', modulus=R('t^4+t^3+t^2+t+1'))
        self.t = self.F.gen()
        self.one = (self.F(0), Integer(0))
        self._elements = [(x, Integer(a)) for x in self.F for a in range(5)]

    def mul(self, g, h):
        return (g[0] + self.t ** g[1] * h[0], (g[1] + h[1]) % 5)

    def inv(self, g):
        return (-(self.t ** ((-g[1]) % 5)) * g[0], (-g[1]) % 5)

    def parse(self, s):
        comps, _ = _split_top(s)
        digits = comps[0]
        v = sum(Integer(d) * self.t ** k for k, d in enumerate(reversed(digits)))
        return (self.F(v), Integer(comps[1]) % 5)

    def fmt(self, g):
        c = [Integer(x) for x in g[0].polynomial().padded_list(4)]
        return '(%s,%d)' % (''.join(str(x) for x in reversed(c)), g[1])

    def apply(self, f, g):
        comps, _ = _split_top(f)
        loc = {'v': g[0], 'a': g[1], 't': self.t}
        return (self.F(sage_eval(comps[0], locals=loc)), Integer(sage_eval(comps[1], locals=loc)) % 5)


class F25Heis(Group):
    """F25 : Heis, with the action given by a field element of order 3 on the first Heisenberg coordinate."""

    def __init__(self, spec='F25[A^2+4A+2]', wspec='1+2A'):
        _, self.F, self.gen = _field(spec)
        self.gname = str(self.gen)
        self.zeta = _field_elt(wspec, self.F, self.gen, self.gname)
        assert self.zeta.multiplicative_order() == 3
        from itertools import product
        self.one = (self.F(0), Integer(0), Integer(0), Integer(0))
        self._elements = [(u,) + tuple(Integer(d) for d in ds) for u in self.F for ds in product(range(3), repeat=3)]

    def mul(self, g, h):
        return (g[0] + self.zeta ** g[1] * h[0],) + _heis_mul(g[1:], h[1:])

    def inv(self, g):
        hi = _heis_inv(g[1:])
        return (-(self.zeta ** hi[0]) * g[0],) + hi

    def parse(self, s):
        left, right = _split_top(s)
        return (_field_elt(left[0], self.F, self.gen, self.gname),) + tuple(Integer(d) for d in right[0])

    def fmt(self, g):
        return '(%s;%s)' % (_field_fmt(g[0], self.F, self.gen, self.gname), ''.join(str(d) for d in g[1:]))

    def apply(self, f, g):
        left, right = _split_top(f)
        assert right == ['xyz']
        return (self.F(sage_eval(left[0], locals={'u': g[0], self.gname: self.gen})),) + tuple(g[1:])


def make_group(line):
    """from the 'group' line of a data file"""
    s = line.split('#')[0].strip()
    if s.startswith('Fq:Z3'):
        d = dict(t.split('=', 1) for t in s.split() if '=' in t)
        return SemidirectZ3([], 'F' + d['q'], d['w'])
    if s.startswith('A x (R:Z3)'):
        d = dict(t.split('=', 1) for t in s.split() if '=' in t)
        Amods = [Integer(t[1:]) for t in d['A'].split('x')]
        return SemidirectZ3(Amods, d['R'], d['w'])
    if s.startswith('(R:Z3)'):
        d = dict(t.split('=', 1) for t in s.split() if '=' in t)
        return SemidirectZ3([], d['R'], d['w'])
    if s.startswith('Z23 x Heis'):
        return HeisProduct(23, False)
    if s.startswith('Z11 x Heis x Z3'):
        return HeisProduct(11, True)
    if s.startswith('F81:Z5'):
        return F81Z5()
    if s.startswith('F25:Heis'):
        d = dict(t.split('=', 1) for t in s.split() if '=' in t)
        spec = d['F25'].replace('F5[', 'F25[', 1)
        return F25Heis(spec, d.get('w', d.get('zeta')))
    raise ValueError(line)


def read_data(path):
    """header (dict of first-word -> rest of line) and sections (name -> list of lines)"""
    head, sections, cur = {}, [], None
    for line in open(path):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith('['):
            cur = (line.strip('[]'), [])
            sections.append(cur)
        elif cur is None:
            k, v = line.split(' ', 1)
            head[k] = v.split('  #')[0].strip()
        else:
            cur[1].append(line.strip())
    return head, sections


def read_block(G, line):
    return [G.parse(p) for p in re.findall(r'\([^()]*\)', line)]


def load_df(path):
    """for Sage users: (G, base_blocks, Q) from a file df/<v>.txt; Q is None for point-regular systems"""
    head, sections = read_data(path)
    G = make_group(head['group'])
    blocks = [read_block(G, l) for name, ls in sections for l in ls]
    Q = None
    if 'hole' in head:
        q = G.parse(head['hole'])
        Q, g = [G.one], q
        while g != G.one:
            Q.append(g)
            g = G.mul(g, q)
    return G, blocks, Q
