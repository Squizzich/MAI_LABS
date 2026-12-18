import wave, array
import math
import os


def read_wav(path):
    with wave.open(path, 'rb') as w:
        assert w.getnchannels() == 1, "нужен моно-файл"
        assert w.getsampwidth() == 2, "нужен 16-битный файл"
        rate = w.getframerate()
        data = array.array('h', w.readframes(w.getnframes()))
    return data, rate


def write_wav(path, data, rate):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(data.tobytes())


def clamp(v):
    return max(-32768, min(32767, v))


def make_sine(path, freq=440, seconds=2, rate=44100, amp=0.5):
    if not 0 <= amp <= 1:
        raise ValueError("Амплитуда должна быть от 0 до 1")
    data = array.array('h')
    for i in range(int(rate * seconds)):
        sample = int(32767 * amp * math.sin(2 * math.pi * freq * i / rate))
        data.append(sample)
    write_wav(path, data, rate)


def change_volume(data, k):
    out = array.array('h')
    for v in data:
        out.append(clamp(int(v * k)))
    return out


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    make_sine("input.wav")
    data, rate = read_wav("input.wav")
    write_wav("quiet.wav", change_volume(data, 0.5), rate)
    write_wav("loud.wav", change_volume(data, 1.5), rate)
