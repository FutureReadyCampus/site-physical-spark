import math


def valid(pose):
    if len(pose) != 4 or any(len(row) != 4 for row in pose):
        return False
    if not all(math.isfinite(x) for row in pose for x in row):
        return False
    if list(pose[-1]) != [0, 0, 0, 1]:
        return False
    a, b, c = [row[:3] for row in pose[:3]]
    for i, u in enumerate((a, b, c)):
        for j, v in enumerate((a, b, c)):
            if abs(sum(x*y for x, y in zip(u, v)) - int(i == j)) > 1e-5:
                return False
    return sum(c[i]*(a[i-2]*b[i-1]-a[i-1]*b[i-2]) for i in range(3)) > 0


def choose(proposals):
    eligible = (p for p in proposals if p.get('collision_free') is True
                and p.get('reachable') is True and math.isfinite(p['score'])
                and valid(p['pose']))
    return max(eligible, key=lambda p: p['score'], default=None)


if __name__ == '__main__':
    candidate = dict(pose=[[1,0,0,.01],[0,1,0,0],[0,0,1,.5],[0,0,0,1]],
                     score=.72, reachable=True, collision_free=True)
    rejected = [dict(candidate, score=.96, collision_free=False),
                dict(candidate, reachable=False), dict(candidate, reachable=None),
                dict(candidate, score=math.nan),
                dict(candidate, pose=[[-1,0,0,0],*candidate['pose'][1:]])]
    assert choose(rejected) is None
    assert choose([*rejected,candidate]) is candidate
    print('5 rejected · 1 candidate selected · score 0.72')
    print('No eligible proposal → None')
