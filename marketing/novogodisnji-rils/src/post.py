"""Camera and film: post.py <frames dir> <audio.wav> <out.mp4> [crf]     (or: post.py --still in.png out.png seed)

Every exposure is held for two frames at 24 fps, like animation shot on twos.
"""
import sys, subprocess, re, os
import numpy as np
import cv2

W, H = 1080, 1920
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W * .80)) ** 2 + ((yy - H * .47) / (H * .66)) ** 2)
VIG = (1 - .15 * np.clip(r - .42, 0, None) ** 1.7)[..., None].astype(np.float32)


def develop(im, k):
    """One exposure: im = BGR uint8, k = running number (seeds grain and weave)."""
    g = np.random.default_rng(9000 + k)
    a = im.astype(np.float32) / 255
    # the camera is bolted down, but not perfectly
    dx, dy = g.normal(0, .32, 2)
    a = cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    a = np.clip(a, 0, 1)
    # lamps glow a little into the lens
    lum = a.max(2, keepdims=True)
    sat = lum - a.min(2, keepdims=True)
    hot = a * np.clip((lum - .86) / .14, 0, 1) * np.clip((sat - .25) / .35, 0, 1)
    s = cv2.resize(hot, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    b = cv2.GaussianBlur(s, (0, 0), 5) * .55 + cv2.GaussianBlur(s, (0, 0), 16) * .75
    a = 1 - (1 - a) * (1 - np.clip(cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR) * .55, 0, 1))
    # print: a soft shoulder, slightly deeper blacks, a touch of colour
    a = a * VIG
    a = a + .055 * np.sin((a - .5) * 2 * np.pi) * -.5 * -1 * (a * (1 - a) * 4) * .9
    y = (a * np.float32([.0722, .7152, .2126])).sum(2, keepdims=True)
    a = y + (a - y) * 1.05
    # grain: finest in the lights, a bit more in the shade; the same on both held frames
    n = g.standard_normal((H, W), np.float32)
    n = .72 * n + .75 * cv2.GaussianBlur(n, (0, 0), .8)
    c = cv2.GaussianBlur(g.standard_normal((H // 2, W // 2, 3), np.float32), (0, 0), .7)
    c = cv2.resize(c, (W, H), interpolation=cv2.INTER_LINEAR)
    amt = .0085 * (1.15 - .55 * y)
    a = a + n[..., None] * amt + c * amt * .55
    return (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)


def order(d):
    fs = []
    for s in ('s0', 's1', 's2', 's3', 's4', 's5'):
        n = int(re.search(r'^N = (\d+)', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), s + '.py')).read(), re.M).group(1))
        fs += [f'{d}/{s}_{f:03d}.png' for f in range(n)]
    return fs


if __name__ == '__main__':
    if sys.argv[1] == '--still':
        cv2.imwrite(sys.argv[3], develop(cv2.imread(sys.argv[2]), int(sys.argv[4])))
        sys.exit()
    d, wav, out = sys.argv[1:4]
    crf = sys.argv[4] if len(sys.argv) > 4 else '16'
    fs = order(d)
    miss = [f for f in fs if not os.path.exists(f)]
    assert not miss, (len(miss), miss[:5])
    assert len(fs) == 308, len(fs)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'warning', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-i', wav,
                          '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p',
                          '-c:v', 'libx264', '-preset', 'slow', '-tune', 'grain', '-crf', crf, '-maxrate', '14M', '-bufsize', '28M', '-profile:v', 'high', '-level', '4.2', '-g', '48', '-bf', '2',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
                          '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', '-t', f'{308 / 12:.4f}', out], stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    cv2.setNumThreads(1)
    with ThreadPoolExecutor(4) as ex:
        for i in range(0, len(fs), 8):
            for im in ex.map(lambda q: develop(cv2.imread(q[1]), q[0]), list(enumerate(fs))[i:i + 8]):
                p.stdin.write(im.tobytes()); p.stdin.write(im.tobytes())
    p.stdin.close()
    sys.exit(p.wait())
