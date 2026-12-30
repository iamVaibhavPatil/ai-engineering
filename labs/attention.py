"""Compare full causal attention with an incremental KV cache on fixed inputs."""
from math import sin, cos, sqrt, exp, isclose

X = [(1.,0.), (0.,1.), (1.,0.)]


def rotate(pair, pos):
    x,y = pair
    return x*cos(pos)-y*sin(pos), x*sin(pos)+y*cos(pos)


def mix(q, keys, values):
    scores = [(q[0]*a + q[1]*b) / sqrt(2) for a,b in keys]
    peak = max(scores)
    weights = [exp(s-peak) for s in scores]
    return tuple(sum(w*v for w,v in zip(weights,col,strict=True))/sum(weights)
                 for col in zip(*values,strict=True))


def full(inputs):
    keys = [rotate(x,i) for i,x in enumerate(inputs)]
    return [mix(rotate(x,i), keys[:i+1], inputs[:i+1])
            for i,x in enumerate(inputs)]


def cached(inputs, reset=False):
    keys, values, out = [], [], []
    for x in inputs:
        position = 0 if reset else len(keys)
        q = rotate(x,position)  # identity Q and K projections for this example
        keys.append(q)
        values.append(x)
        out.append(mix(q,keys,values))
    return out


if __name__ == "__main__":
    for actual, expected in zip(cached(X), full(X), strict=True):
        assert all(isclose(a,b) for a,b in zip(actual,expected,strict=True))
    assert full(X)[:2] == full(X[:2]+[(10.,20.)])[:2]
    assert cached(X, reset=True)[-1] != full(X)[-1]
    print("full", full(X))
    print("cached", cached(X))
    print("bad positions", cached(X, reset=True))
