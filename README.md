# boi
An ascii video file format

## Interesting, tell me more
So basically, this is a script which allows you to convert any videos in general to an ascii format. You can run the video on your terminal, and like... larp. Things like that.

### Screenshot

<img width="480" height="270" alt="boiRun" src="https://github.com/user-attachments/assets/f6c84fa7-6300-41b5-b71d-2cae40ae604e" />

The Amazing Digital Circus converted to .boi file format.

<img width="480" height="270" alt="boiConvert" src="https://github.com/user-attachments/assets/79d2b729-2549-4c22-9be3-e0820838e19d" />

Converting a video to .boi

## Usage
1. Make sure python and FFmpeg is installed
2. Install the code, and unzip it
3. Make the script executable, and move it to local/bin
   ```
   cd /Path/To/The/Folder
   chmod +x boi.py
   cp boi.py ~/.local/bin/boi
   ```
4. Run it\
   To convert:
   ```
   boi convert video.mp4
   ```
   To run:
   ```
   boi run video.boi
   ```
   You can also run video with an audio:
   ```
   boi run video.boi audio.m4a
   ```
