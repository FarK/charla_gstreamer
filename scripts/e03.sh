#!/bin/bash

# v4l2-ctl -d /dev/video4 --list-formats-ext

gst-launch-1.0 -e \
	v4l2src device=/dev/video4 \
	! decodebin \
	! tee name=t \
	t. \
	! queue \
	! videoconvertscale \
	! video/x-raw,width=800 \
	! xvimagesink async=false \
	t. \
	! queue \
	! videconvert \
	! x264enc speed-preset=fast tune=zerolatency \
	! mp4mux \
	! filesink location=video.mp4 \
	;
