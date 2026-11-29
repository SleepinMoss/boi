# boi
An ascii video file format

## Interesting, tell me more
So basically, this is a script which allows you to convert any videos in general to an ascii format (.boi file format). You can run the video on your terminal, and like... larp. Things like that. 

### Screenshot

<img width="480" height="270" alt="boiRun" src="https://github.com/user-attachments/assets/f6c84fa7-6300-41b5-b71d-2cae40ae604e" />

The Amazing Digital Circus converted to .boi file format.

<img width="480" height="270" alt="boiConvert" src="https://github.com/user-attachments/assets/79d2b729-2549-4c22-9be3-e0820838e19d" />

Converting a video to .boi

## Features
- Convert videos into ASCII video files (`.boi`)
- Play ASCII videos directly in your terminal
- Optional external audio playback
- Run-length encoding (RLE) to reduce file size
- Pause video
- Adjustable conversion width

## Limitations
- Video dimensions are limited by your terminal size, although some terminal emulators allow you to zoom out.
- Playback performance depends on your terminal emulator.
- Audio and video synchronization may vary between systems.
- Converted files can be considerably larger than their original videos.

## Requirements
- Python 3
- FFmpeg
- FFprobe
- A terminal emulator that supports ANSI escape sequences

## Installation
1. Make sure requirements are installed
2. Install the code, and unzip it
3. Make the script executable, and move it to local/bin
   ```
   cd /Path/To/The/Folder
   chmod +x boi.py
   cp boi.py ~/.local/bin/boi
   ```

## Usage
### Conversion
   ```
   boi convert video.mp4
   ```
### Run video
   ```
   boi run video.boi
   ```
### Run with audio
   ```
   boi run video.boi audio.m4a
   ```

## How how how how how
FFmpeg black magic.../
Just kidding, it is quite simple actually, so how the conversion works is, it first convert video to a smaller size and turn it grayscale using FFmpeg. FFmpeg also extracts every frame and passes it to the scropt. The script reads each pixel value (how bright or dark it is), converts it into a character (#, @, %, etc.), and puts it into a list. Also while converting, it compresses every line (horizontally) using Run-Length Encoding (RLE), basically it looks for repeating character and put how many times its being repeated instead of saving every character (##### turns into 5#). Finally, it saves the whole list containing each pixel of every frame to a .boi file. Thats it!/
How it runs video? This is very simple, it just reads every line of .boi file and print it to the terminal. After a whole frame is printed, it will pause then prints another frame (how long a frame pause is decided by one divided by the number of FPS a video has. For example, a 30 FPS video will pause 0.033 second each frame). How does it decode the compression? It simply detects if it sees a number, then repeat the next character after that number (5# to #####)./
Audio? Haha, i just make it plays another audio file in the background

## License
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
