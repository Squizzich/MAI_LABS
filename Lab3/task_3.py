import array
import os
from main import read_wav, write_wav, clamp


def quantize(data, step):
    out = array.array('h')
    for v in data:
        out.append(clamp((v // step) * step))
    return out


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    data, rate = read_wav("input.wav")
    for step in (100, 1000, 5000):
        out = quantize(data, step)
        write_wav(f"out_{step}.wav", out, rate)
        print(step, len(set(out)))
    write_wav("output.wav", out, rate)
