import math


def locate(pixels, fx, fy, cx, cy):
    if not pixels or fx <= 0 or fy <= 0:
        raise ValueError('mask or calibration')
    points = []
    for u, v, mm in pixels:
        if mm is None or not math.isfinite(mm) or mm <= 0:
            continue
        z = mm / 1000
        points.append(((u-cx)*z/fx, (v-cy)*z/fy, z))
    if not points:
        return {'pixel': tuple(sum(p[i] for p in pixels)/len(pixels) for i in (0, 1))}
    center = tuple(sum(col)/len(col) for col in zip(*points))
    return {'camera_m': center, 'points': points}


if __name__ == '__main__':
    intrinsics = (500, 500, 320, 240)
    cup = [(320, 240, 500), (340, 240, 500), (330, 250, 0)]
    result = locate(cup, *intrinsics)
    assert result['camera_m'] == (0.01, 0.0, 0.5)
    assert len(result['points']) == 2
    print('3 pixels / 2 valid · camera XYZ (m)', result['camera_m'])
    webcam = locate([(320, 240, None), (340, 240, None)], *intrinsics)
    assert webcam == {'pixel': (330, 240)}
    print('RGB only · no metric depth', webcam)
