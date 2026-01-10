import librosa
import numpy as np
from dtw import *

_8khz_file = "8kHz ZB_01.wav"
gsm_file = "GSM ZB_01.wav"

sr = 8_000_000

(sig_8khz, rate) = librosa.load(_8khz_file, sr=sr, mono=True,  dtype=np.float32)

(sig_gsm, rate) = librosa.load(gsm_file, sr=sr, mono=True,  dtype=np.float32)

np.set_printoptions(edgeitems=17, precision=3)

# Assume 'y' is the audio time series and 'sr' is the sample rate
mfccs_8khz = librosa.feature.mfcc(y=sig_8khz, sr=sr, n_mfcc=16, n_fft=2048, hop_length=1024)

print("8khz 0")
print(mfccs_8khz[1:, 0])
print("8khz 1")
print(mfccs_8khz[1:, 1])
print("8khz 2")
print(mfccs_8khz[1:, 2])
print("8khz 3")
print(mfccs_8khz[1:, 3])

mfccs_gsm = librosa.feature.mfcc(y=sig_gsm, sr=sr, n_mfcc=16, n_fft=2048, hop_length=1024)

print("gsm 0")
print(mfccs_gsm[1:, 0])
print("gsm 1")
print(mfccs_gsm[1:, 1])
print("gsm 2")
print(mfccs_gsm[1:, 2])
print("gsm 3")
print(mfccs_gsm[1:, 3])


print("DTW!")

query = np.transpose(mfccs_8khz[1:, :])
reference = np.transpose(mfccs_gsm[1:, :])

alignment = dtw(query, reference, keep_internals=True, dist_method="euclidean", step_pattern='symmetric2')

distance_normalized = alignment.distance / (query.size + reference.size)

print("distance: ", distance_normalized)

import matplotlib.pyplot as plt;

plt.plot(alignment.index1, alignment.index2)  

plt.show()

# alignment.plot(type="twoway", offset=1)

#alignment.plot(type="twoway")