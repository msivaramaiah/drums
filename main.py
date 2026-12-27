import os
import wave
import struct
import math
import random
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.audio import SoundLoader
from kivy.core.window import Window

Window.clearcolor = (0.08, 0.08, 0.1, 1)

def generate_drum_wavs():
    """ఆడియో ఫైల్స్ లేకుండానే ఆఫ్‌లైన్‌లో డ్రమ్ సౌండ్స్ తయారు చేస్తుంది"""
    os.makedirs("sounds", exist_ok=True)
    rate = 22050

    def save_wav(filename, samples):
        filepath = os.path.join("sounds", filename)
        if os.path.exists(filepath):
            return filepath
        with wave.open(filepath, "w") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            data = b"".join(
                struct.pack("<h", max(-32767, min(32767, int(s * 32767))))
                for s in samples
            )
            w.writeframes(data)
        return filepath

    # 1. Kick Drum (Deep Bass)
    kick = [
        math.sin(2 * math.pi * (140 * math.exp(-i / (rate * 0.06)) + 40) * (i / rate))
        * math.exp(-i / (rate * 0.15))
        for i in range(int(rate * 0.4))
    ]
    save_wav("kick.wav", kick)

    # 2. Snare Drum (Tone + Noise)
    snare = [
        (
            0.5 * math.sin(2 * math.pi * 180 * (i / rate)) * math.exp(-i / (rate * 0.05))
            + 0.7 * random.uniform(-1, 1) * math.exp(-i / (rate * 0.08))
        )
        for i in range(int(rate * 0.25))
    ]
    save_wav("snare.wav", snare)

    # 3. Closed Hi-Hat (Crisp Metallic)
    hihat = [
        random.uniform(-1, 1) * math.exp(-i / (rate * 0.02))
        for i in range(int(rate * 0.08))
    ]
    save_wav("hihat.wav", hihat)

    # 4. Tom Drum (Mid Punch)
    tom = [
        math.sin(2 * math.pi * (220 * math.exp(-i / (rate * 0.1)) + 90) * (i / rate))
        * math.exp(-i / (rate * 0.18))
        for i in range(int(rate * 0.4))
    ]
    save_wav("tom.wav", tom)

    # 5. Crash Cymbal (Long Wash)
    crash = [
        random.uniform(-1, 1) * math.exp(-i / (rate * 0.35))
        for i in range(int(rate * 0.9))
    ]
    save_wav("crash.wav", crash)

    # 6. Clap (Sharp Burst)
    clap = []
    for i in range(int(rate * 0.2)):
        env = math.exp(-i / (rate * 0.05))
        if i < rate * 0.03:
            env *= (1 if int(i / (rate * 0.008)) % 2 == 0 else 0.2)
        clap.append(random.uniform(-1, 1) * env)
    save_wav("clap.wav", clap)


class DrumPad(Button):
    def __init__(self, label_text, sound_file, pad_color, **kwargs):
        super().__init__(**kwargs)
        self.text = label_text
        self.font_size = '22sp'
        self.bold = True
        self.background_normal = ''
        self.default_color = pad_color
        self.background_color = pad_color
        self.sound = SoundLoader.load(sound_file)

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self.background_color = (1, 1, 1, 0.9)  # టచ్ చేసినప్పుడు ఫ్లాష్ ఎఫెక్ట్
            if self.sound:
                self.sound.stop()
                self.sound.play()
            return True
        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        self.background_color = self.default_color
        return super().on_touch_up(touch)


class DrumsApp(App):
    def build(self):
        generate_drum_wavs()

        root = BoxLayout(orientation='vertical', padding=15, spacing=12)
        header = Label(
            text="OFFLINE POCKET DRUMS",
            font_size='20sp',
            bold=True,
            size_hint=(1, 0.1),
            color=(0.9, 0.9, 0.9, 1)
        )
        root.add_widget(header)

        grid = GridLayout(cols=2, spacing=15, size_hint=(1, 0.9))

        pads = [
            ("CRASH", "sounds/crash.wav", (0.85, 0.55, 0.1, 1)),
            ("HI-HAT", "sounds/hihat.wav", (0.15, 0.65, 0.75, 1)),
            ("TOM", "sounds/tom.wav", (0.55, 0.25, 0.75, 1)),
            ("CLAP", "sounds/clap.wav", (0.85, 0.25, 0.45, 1)),
            ("SNARE", "sounds/snare.wav", (0.2, 0.7, 0.35, 1)),
            ("KICK", "sounds/kick.wav", (0.85, 0.2, 0.2, 1)),
        ]

        for name, path, color in pads:
            grid.add_widget(DrumPad(name, path, color))

        root.add_widget(grid)
        return root


if __name__ == '__main__':
    DrumsApp().run()
