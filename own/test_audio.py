from own.audio import AudioSource
from own.level import sound_level

mic = AudioSource(48000, 4800)

try:
    mic.start()
    while True:
        output_block = mic.get_block()
        sound = sound_level(output_block)
        if sound > -15:
            print(f"ШУМ: {sound}")
        else:
            print(f"НОРМА: {sound}")
except KeyboardInterrupt:
    print("Programm was stopped")
finally:
    mic.stop()

# пошуметь на месте парней чтобы понять какие звуки считаються ниже порога и как решить проблему с рассположением микрофона для равномерного захвата