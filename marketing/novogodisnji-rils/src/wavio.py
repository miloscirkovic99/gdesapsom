import wave, numpy as np
SR = 48000
def load(path):
    w = wave.open(path); n, ch, sw = w.getnframes(), w.getnchannels(), w.getsampwidth()
    b = w.readframes(n); w.close()
    if sw == 3:
        a = np.frombuffer(b, np.uint8).reshape(-1, 3).astype(np.int32)
        a = (a[:, 0] | (a[:, 1] << 8) | (a[:, 2] << 16)); a = np.where(a & 0x800000, a - 0x1000000, a) / 8388608.0
    else:
        a = np.frombuffer(b, np.int16) / 32768.0
    return a.reshape(-1, ch)
def save(path, x):
    x = np.clip(x, -1, 1)
    a = (x * 8388607).astype(np.int32)
    b = np.empty(a.shape + (3,), np.uint8)
    b[..., 0], b[..., 1], b[..., 2] = a & 255, (a >> 8) & 255, (a >> 16) & 255
    w = wave.open(path, 'w'); w.setnchannels(x.shape[1]); w.setsampwidth(3); w.setframerate(SR); w.writeframes(b.tobytes()); w.close()
