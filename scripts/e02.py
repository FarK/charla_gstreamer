#!/bin/env python3

import sys
from time import sleep
import gi
gi.require_version('Gst', '1.0')
from gi.repository import Gst

Gst.init([])
pipeline = Gst.parse_launch("""
    videotestsrc ! autovideosink
""")

pipeline.set_state(Gst.State.PAUSED)
sleep(2)
pipeline.set_state(Gst.State.PLAYING)
sleep(2)
pipeline.set_state(Gst.State.NULL)
