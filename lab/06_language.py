def preview(command, regions, grasps):
    labels = {'빨간 컵 집어': 'red cup', 'pick up the red cup': 'red cup'}
    target = labels.get(command.strip().lower())
    if not target:
        return 'clarify command'
    hits = [r for r in regions if r['label'] == target]
    if len(hits) != 1:
        return 'clarify object'
    obj = hits[0]
    if any(r['id'] == obj['id'] and r is not obj for r in regions):
        return 'ambiguous region id'
    key = (obj['frame'], obj['id'])
    if key not in grasps or grasps[key] is None:
        return 'no matching grasp'
    return ('preview only', *key, grasps[key])


if __name__ == '__main__':
    cup = dict(frame=10,id=1,label='red cup')
    other = dict(frame=10,id=2,label='blue cup')
    command = '빨간 컵 집어'
    proposals = {(10,1): 'g1', (10,2): 'g2'}
    cases = [
        (command,[cup,other],proposals,('preview only',10,1,'g1')),
        (command,[other],proposals,'clarify object'),
        (command,[cup,dict(cup,id=3)],proposals,'clarify object'),
        ('저거 집어',[cup],proposals,'clarify command'),
        (command,[cup],{(9,1):'old'},'no matching grasp'),
        (command,[cup],{(10,2):'other'},'no matching grasp')]
    for text, objects, candidates, expected in cases:
        assert preview(text,objects,candidates)==expected
        print(text, '→', expected)
