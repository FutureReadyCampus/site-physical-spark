import argparse


def quote(people, cameras, owned, arm_cost, depth_cost, webcam_cost):
    if people < 1 or cameras < 1 or cameras > people or not 0 <= owned <= cameras:
        raise ValueError('check class size and camera counts')
    if min(arm_cost, depth_cost, webcam_cost) < 0:
        raise ValueError('negative price')
    total = people*(arm_cost+webcam_cost)+(cameras-owned)*depth_cost
    return total, max(total-500*people,0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for key, default in dict(people=1,cameras=1,owned=0,arm_cost=250,depth_cost=344,webcam_cost=20).items():
        parser.add_argument('--'+key,type=int,default=default)
    assert quote(1,1,0,130,344,20)==(494,0)
    assert quote(1,1,0,250,344,20)==(614,114)
    assert quote(4,2,1,250,344,20)==(1424,0)
    total, gap = quote(**vars(parser.parse_args()))
    print(f'Equipment USD {total} / over budget USD {gap}')
