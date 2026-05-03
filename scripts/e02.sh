#!/bin/bash

gst-launch-1.0 \
	videotestsrc \
	! video/x-raw,\
		width=800,height=800,\
		format=RGBA,\
		framerate=2/1 \
	! timeoverlay \
	! videoconvert \
	! fpsdisplaysink \
	;
