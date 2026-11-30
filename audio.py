import queue
import sounddevice as sd

class AudioSource:
    def __init__(self, sample_rate, block_size, device=None):
        self.sample_rate = sample_rate
        self.block_size = block_size
        self.queue = queue.Queue()
        self.device = device
        self.stream = None

    # time, status for future things
    def _callback(self, data_array, frames, time, status):
        self.queue.put(data_array.copy())

    # !!! write stream argument
    def start(self):
        self._stream = sd.InputStream() 
        self._stream.start()
    

