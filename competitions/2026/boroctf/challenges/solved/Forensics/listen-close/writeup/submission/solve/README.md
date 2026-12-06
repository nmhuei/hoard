Manual visual solve — see writeup.

Run the following command (inside the ctftools sandbox) to produce the spectrogram image,
then read the flag text from the 2–8 kHz band:

    sox handout/chal.wav -n spectrogram -o spec.png -x 3000 -y 1200 -z 90

The flag `boroCTF{Sp3c^R0}` is painted as broadband-noise text visible in the output image.
No automated script extracts the flag — the final step is visual glyph recognition.
