#!/bin/bash

gst-launch-1.0 \
	videotestsrc \
	! theoraenc \
	! mux. \
	\
	audiotestsrc wave=blue-noise \
	! vorbisenc \
	! mux. \
	\
	oggmux name=mux \
	! filesink location=video.ogg \
	;
