import numpy as np

def sound_level(data_block):
    rms = np.sqrt(np.mean(data_block**2))
    db = 20 * np.log10(rms + 1e-10)  #small value to get rid of none error 
    return round(db, 2)
     