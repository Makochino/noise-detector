from audio import AudioSource

mic = AudioSource(48000, 4800)

try:
    mic.start()
    while True:
        output_block = mic.get_block()
        print(output_block.shape)
except KeyboardInterrupt:
    print("Programm was stopped")
finally:
    mic.stop()