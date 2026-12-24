from queue import Queue
import sounddevice as sd


class AudioSource:
    def __init__(self, sample_rate, block_size, device=None):
        self.sample_rate = sample_rate
        self.block_size = block_size
        self.queue = Queue()
        self.device = device
        self.stream = None


    def _callback(self, block_array, sample_number, time, status):
        self.queue.put(block_array.copy())


    def start(self):
        self.stream = sd.InputStream(
            samplerate = self.sample_rate,
            blocksize = self.block_size,
            channels = 1,
            device = self.device,
            callback = self._callback)
        self.stream.start()


    def get_block(self):
        return self.queue.get(timeout=1)


    def stop(self):
        if self.stream is not None:
            self.stream.stop()
            self.stream.close()



    




