# boi
An ascii video file format
## Interesting, tell me more
So basically, this is a script which allows you to convert any videos in general to an ascii format. You can run the video on your terminal, and like... larp. Things like that.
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
