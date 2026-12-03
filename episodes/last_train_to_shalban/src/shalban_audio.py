"""Procedural, time-coded train, rain, car and haunted house sound design."""

import math
from pathlib import Path
import subprocess

import numpy as np
from scipy import signal
from scipy.io import wavfile

RATE = 44100


def build_master_soundtrack(output, assets, dialogue, duration):
    samples = round(duration * RATE)
    rng = np.random.default_rng(2026)
    time = np.arange(samples) / RATE
    mix = np.zeros((samples, 2), dtype=np.float64)
    rain_filter = signal.butter(2, (320, 3450), fs=RATE, btype="bandpass", output="sos")
    for channel in range(2):
        rain = signal.sosfilt(rain_filter, rng.standard_normal(samples))
        outside = np.interp(time, [0, 8, 16, 31, 39, 45, 52, 53, 60],
                            [1.1, 0.94, 0.52, 0.7, 1.05, 0.72, 0.76, 0.24, 0.26])
        mix[:, channel] = rain * (0.034 * outside)

    def place(start, data, pan=0.0):
        first = round(start * RATE)
        length = min(len(data), samples - first)
        mix[first:first + length, 0] += data[:length] * math.sqrt(1 - pan)
        mix[first:first + length, 1] += data[:length] * math.sqrt(1 + pan)

    low_drone = (
        np.sin(2 * np.pi * 73.4 * time) * 0.031
        + np.sin(2 * np.pi * 77.8 * time + 0.28 * np.sin(1.1 * time)) * 0.018
        + np.sin(2 * np.pi * 110 * time) * 0.012
    )
    low_drone *= np.interp(time, [0, 8, 18, 32, 44, 51, 56, 60],
                           [0.9, 0.7, 0.35, 0.7, 0.95, 0.48, 1.55, 0.0])
    place(0, low_drone)

    def rumble(start, length, amplitude, band, pan=0.0):
        local_time = np.arange(round(length * RATE)) / RATE
        filter_coefficients = signal.butter(2, band, fs=RATE, btype="bandpass", output="sos")
        filtered = signal.sosfilt(filter_coefficients, rng.standard_normal(len(local_time)))
        envelope = np.minimum(1, local_time * 95) * np.exp(-3.9 * local_time / length)
        place(start, filtered * envelope * amplitude, pan)

    rail_time = np.arange(round(8.6 * RATE)) / RATE
    speed = np.maximum(0, 1 - (rail_time / 8.6) ** 1.7)
    phase = np.cumsum(2 * np.pi * (34 + 22 * speed) / RATE)
    engine = (0.067 * np.sin(phase) + 0.029 * np.sin(2 * phase) + 0.015 * np.sin(3 * phase))
    engine *= np.interp(rail_time, [0, 0.9, 5.5, 8.6], [0.09, 0.85, 0.82, 0])
    place(0, engine, -0.24)
    for start in (0.46, 0.72, 1.05, 1.35, 1.67, 1.99, 2.35, 2.74, 3.18,
                  3.62, 4.11, 4.65, 5.25, 5.88, 6.57, 7.39):
        rumble(start, 0.21, 0.28, (100, 1060), min(0.65, start / 5 - 0.68))
        rumble(start + 0.12, 0.12, 0.16, (256, 1670), 0.20)
    horn_time = np.arange(round(1.45 * RATE)) / RATE
    horn_envelope = np.sin(np.pi * horn_time / 1.45) ** 0.8
    horn = sum(weight * np.sin(2 * np.pi * frequency * horn_time)
               for weight, frequency in ((1, 218), (0.64, 274), (0.29, 437)))
    place(3.65, horn * horn_envelope * 0.045, 0.23)
    rumble(6.30, 2.2, 0.20, (676, 2580), 0.30)

    def bell(start, amplitude, pan):
        ring_time = np.arange(round(3.6 * RATE)) / RATE
        ring = sum(weight * np.sin(2 * np.pi * frequency * ring_time) * np.exp(-decay * ring_time)
                   for frequency, weight, decay in ((388, 1, 1.42), (678, 0.58, 2.1),
                                                    (1054, 0.35, 3.4), (1649, 0.14, 4.9)))
        ring *= np.minimum(1.0, ring_time * 310) * amplitude
        place(start, ring, pan)
        place(start + 0.19, ring * 0.14, -0.35 * pan)

    bell(8.06, 0.075, -0.25)
    for start in np.arange(8.81, 15.65, 0.54):
        rumble(start, 0.16, 0.16, (155, 1480), -0.24)
        rumble(start + 0.15, 0.13, 0.095, (190, 1120), 0.24)
    for start in (16.03, 17.30):
        rumble(start, 0.15, 0.095, (740, 2950), 0.33)

    drive_time = np.arange(round(14.05 * RATE)) / RATE
    drive_speed = np.interp(drive_time, [0, 0.8, 4.2, 8.4, 11, 14.05], [0, 0.9, 1, 0.84, 0.4, 0])
    phase = np.cumsum(2 * np.pi * (31 + 27 * drive_speed) / RATE)
    motor = (0.065 * np.sin(phase) + 0.028 * np.sin(2 * phase) + 0.016 * np.sin(3 * phase))
    motor *= drive_speed
    spray_filter = signal.butter(2, (190, 1340), fs=RATE, btype="bandpass", output="sos")
    tire_spray = signal.sosfilt(spray_filter, rng.standard_normal(len(drive_time)))
    place(31, motor + 0.09 * tire_spray * drive_speed, 0.05)
    for start in (31.82, 34.5, 36.6, 38.72):
        rumble(start, 0.48, 0.17, (410, 2300), 0.31)
    rumble(39.37, 4.5, 0.20, (55, 178), -0.2)

    for start in np.arange(45.2, 50.78, 0.60):
        rumble(start, 0.18, 0.19, (215, 1870), -0.22)
        rumble(start + 0.20, 0.16, 0.105, (210, 1480), 0.3)
    bell(51.15, 0.19, 0.51)
    rumble(52.06, 1.75, 0.47, (74, 410), 0.30)
    rumble(52.24, 1.14, 0.16, (470, 1460), 0.36)
    for start in (53.04, 53.20, 54.10, 54.25, 57.86, 58.00):
        rumble(start, 0.21, 0.24, (47, 145))
    sting_time = np.arange(round(1.45 * RATE)) / RATE
    sting = sum(np.sin(2 * np.pi * frequency * sting_time) for frequency in (261.6, 370, 392))
    place(58.30, sting * np.minimum(1, sting_time * 21) * np.exp(-2.8 * sting_time) * 0.038)
    bell(58.48, 0.082, -0.33)

    pans = {"anika": -0.19, "parul": 0.21, "kabir": -0.13, "nirmal": 0.23, "grandmother": 0.17}
    for line in dialogue:
        rate, raw = wavfile.read(assets / "audio" / f"{line['id']}.wav")
        if rate != RATE:
            raise ValueError(f"Dialogue must be prepared at {RATE} Hz")
        voice = raw.astype(np.float64) / 32768.0
        voice *= 0.37 / max(0.05, np.quantile(np.abs(voice), 0.985))
        voice = np.tanh(voice)
        pan = pans[line["speaker"]]
        place(line["start"], voice, pan)
        if line["speaker"] == "grandmother":
            place(line["start"] + 0.16, voice * 0.25, -0.38)
            place(line["start"] + 0.36, voice * 0.10, 0.41)

    fade = round(0.82 * RATE)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
    raw_wav = Path(output).with_suffix(".unmastered.wav")
    wavfile.write(raw_wav, RATE, (np.clip(mix, -0.98, 0.98) * 32767).astype(np.int16))
    subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw_wav), "-af",
         "highpass=f=45,loudnorm=I=-16:TP=-1.5:LRA=8", "-ar", str(RATE), "-ac", "2", str(output)],
        check=True,
    )
    raw_wav.unlink()
