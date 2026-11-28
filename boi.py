#!/usr/bin/env python3

import sys
import os
import signal
import subprocess
import time
import tty
import termios
import select
from time import sleep
from fractions import Fraction
import shutil

def runVideo(file, audio):
    with open(file, "r") as f:
    	head = f.readline().strip()
    	fps = head.split(",")[0]
    	width = int(head.split(",")[1])
    	height = int(head.split(",")[2])
    	terminalWidth = shutil.get_terminal_size().columns

    	if terminalWidth <= width:
    		print("Terminal size is too small, pls zoom out Ctrl+Shift+-")
    		while terminalWidth <= width:
    			terminalWidth = shutil.get_terminal_size().columns
    	
    	terminalHeight = shutil.get_terminal_size().lines
    	paddingLeft = (terminalWidth - width) // 2
    	paddingTop = ((terminalHeight - height) // 2) - 1
    
    	if audio != None:
    		audio = subprocess.Popen(["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", audio])
    
    	os.system("clear")
    	print("\033[H", "\n" * paddingTop)
    	i = height
    	
    	time.sleep(0.2)
    	
    	frameDuration = 1 / float(fps)
    	startTime = time.monotonic()
    	frameNumber = 0
    	paused = False
    	quitVideo = False
    	
    	oldSettings = termios.tcgetattr(sys.stdin)
    	
    	try:
    		tty.setcbreak(sys.stdin.fileno())
    		
    		for line in f:
    			number = ""
    			cleanLine = ""
    			for char in line.strip("\n"):
    				if char.isdigit():
    					number += char
    				else:
    					if number == "":
    						cleanLine += char
    					else:
    						cleanLine += char*int(number)
    						number = ""
    			print(" " * paddingLeft + cleanLine)
    			i -= 1
    			if i == 0:
    				i = height
    				frameNumber += 1
    				targetTime = startTime + frameNumber * frameDuration
    				remaining = targetTime - time.monotonic()
    				if remaining > 0: time.sleep(remaining)
    				print("\033[H \033[?25l", "\n" * paddingTop)
    				
    				if select.select([sys.stdin],[],[],0)[0]:
    					key = sys.stdin.read(1)
    					if key == "q":
    						quitVideo = True
    						break
    					elif key == " ":
    						paused = not paused
    						pauseStart = time.monotonic()
    						if audio is not None:
    							os.kill(audio.pid, signal.SIGSTOP)
    				
    				while paused:
    					if select.select([sys.stdin],[],[],0.1)[0]:
    						key = sys.stdin.read(1)
    						if key == "q":
    							quitVideo = True
    							break
    						elif key == " ":
    							paused = False
    							if audio is not None:
    								os.kill(audio.pid, signal.SIGCONT)
    							startTime += time.monotonic() - pauseStart
    						
    				if quitVideo:
    					break

    	finally:
    		termios.tcsetattr(
    			sys.stdin.fileno(),
    			termios.TCSADRAIN,
    			oldSettings
    		)
    		
    	os.system("clear")

def readFrame(pipe, size):
	data = bytearray()
	while len(data) < size:
		chunk = pipe.read(size-len(data))
		if not chunk:
			break
		data.extend(chunk)
	if len(data) != size:
		return None
	return data

def asciiIzer(value):
	if value < 20:
		return " "
	elif value < 40:
		return "."
	elif value < 60:
		return ","
	elif value < 80:
		return ":"
	elif value < 100:
		return ";"
	elif value < 120:
		return "-"
	elif value < 140:
		return "="
	elif value < 160:
		return "+"
	elif value < 180:
		return "*"
	elif value < 200:
		return "#"
	elif value < 220:
		return "%"
	elif value < 240:
		return "$"
	else:
		return "@"

def convert(video):
	width = int(input("Width: "))
	sourceData = subprocess.check_output([
		"ffprobe", "-v", "error",
		"-select_streams", "v:0",
		"-show_entries",
		"stream=width,height,avg_frame_rate,nb_frames",
		"-of", "csv=p=0",
		video
	]).decode().strip().split(",")
	
	sourceWidth = int(sourceData[0])
	sourceHeight = int(sourceData[1])
	fps = float(Fraction(sourceData[2]))
	sourceTotalFrame = sourceData[3]
	height = int(sourceHeight * width / sourceWidth * 0.4)
	frameSize = height * width

	exportFrames = [
    	"ffmpeg",
    	"-v", "error",
    	"-i", video,
    	"-vf", f"scale={width}:{height},format=gray",
    	"-f", "rawvideo",
    	"-pix_fmt", "gray",
    	"pipe:1"
    	]
    
	process = subprocess.Popen(
        exportFrames,
        stdout=subprocess.PIPE
    )

	videoName = video.split("/")[-1]
	videoName = videoName.split(".")[0]
	boiFile = "/home/moss/Videos/" + videoName + ".boi"
	frameCount = 1
	try:
		with open(boiFile, "w") as f:
			f.write(f"{fps},{width},{height}\n")
			while True:
				frame = readFrame(
					process.stdout,
					frameSize
				)
				if frame is None:
					break
					
				asciiFrame = ""
				lastCharacter = ""
				i = 0
				
				for value in frame:
					char = asciiIzer(value)
					if lastCharacter != "":
						if lastCharacter[-1] == char:
							if len(lastCharacter) == 1:
								lastCharacter += char
							else:
								if lastCharacter[0].isdigit():
									count = lastCharacter[:-1]
									lastCharacter = str(int(count)+1) + char
								else:
									lastCharacter = "3"+char
						else:
							asciiFrame += lastCharacter
							lastCharacter = char
					else:
						asciiFrame += lastCharacter
						lastCharacter = char
					i += 1
					if i == width:
						asciiFrame += lastCharacter + "\n"
						lastCharacter = ""
						i = 0
					
				f.write(asciiFrame)
				print(f"Converted frame {frameCount}/{sourceTotalFrame}",end="\r",flush=True)	
				frameCount += 1

	finally:
		process.stdout.close()
	returnCode = process.wait()
	
	if returnCode != 0:
		print("FFmpeg broke")
		return
	print(f"Saved to {boiFile}")

if sys.argv[1] == "run":
	try:
		print("\033[?25l", end="")
		if len(sys.argv) > 3:
			runVideo(sys.argv[2],sys.argv[3])
		else:
			runVideo(sys.argv[2],None)
	finally:
		print("\033[?25h", end="")
elif sys.argv[1] == "convert":
    video = sys.argv[2]
    print(video)
    convert(video)
else:
    print(f"Mate, '{sys.argv[1]}' is not a valid command..")
