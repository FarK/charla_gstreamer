#!/bin/env python

import gi
import sys
import signal
gi.require_version('Gst', '1.0')
gi.require_version('Gtk', '3.0')
from gi.repository import Gst, Gtk, Gdk, GLib


def get_res_form_caps(caps):
    s = caps.get_structure(0)
    (_,res_w), (_,res_h) = s.get_int("width"), s.get_int("height")
    return res_w, res_h

class ScreenCast:
    def __init__(self, argv):
        Gst.init(argv)
        camera = sys.argv[1] if len(sys.argv) > 1 else "/dev/video0"
        rec_file = sys.argv[2] if len(sys.argv) > 2 else "rec.mp4"

        # Build our pipeline
        self.pipeline = Gst.parse_launch(f"""
            ximagesrc
            ! queue
            ! mixer.sink_0

            v4l2src
                device={camera}
            ! decodebin
            ! videoconvertscale
            ! capsfilter
                caps=video/x-raw,width=200,height=200
                name=overlay_caps
            ! queue
            ! mixer.sink_1

            compositor
                name=mixer
                background=black
            ! tee name=t

            t.
            ! queue
            ! videoconvert
            ! gtksink
                name=vsink
                force-aspect-ratio=false
                sync=false

            t.
            ! queue
            ! videoconvertscale
            ! openh264enc bitrate=3072000
            ! video/x-h264,
                    width=[2,2048,2],
                    height=[2,2048,2],
                    profile=main
            ! h264parse
            ! mp4mux
            ! filesink
                location={rec_file}

        """)

        # Keep what it's interesting
        self.mixer = self.pipeline.get_by_name("mixer")
        self.overlay_caps = self.pipeline.get_by_name("overlay_caps")
        self.overlay_pad = self.mixer.get_static_pad("sink_1")
        self.video_sink = self.pipeline.get_by_name("vsink")

        # Take the GtkWidget from gtksink and connect some mouse callbacks
        video_widget = self.video_sink.get_property("widget")
        video_widget.set_events(
            Gdk.EventMask.BUTTON1_MOTION_MASK
            | Gdk.EventMask.BUTTON_PRESS_MASK
            | Gdk.EventMask.SCROLL_MASK
        )
        video_widget.connect("motion-notify-event", self.mouse_motion_cb)
        video_widget.connect("scroll-event", self.scroll_cb)

        # To handle exit gracefully we need to...
        # 1. Intercept SIGINT (Ctrl-C) to send an End-Of-Stream event
        # 2. Wait for the EOS event to reach the end of the pipeline

        signal.signal(signal.SIGINT, self.signal_cb)  # 1. Intercept SIGINT

        # 2. Listen to GStreamer bus messages, waiting for an EOS
        self.loop = GLib.MainLoop()
        bus = self.pipeline.get_bus()
        bus.add_signal_watch()
        bus.connect("message", self.bus_message_cb, self.loop)

    def bus_message_cb(self, bus, message, loop):
        if message.type == Gst.MessageType.EOS:
            print("Closing...")
            self.pipeline.set_state(Gst.State.NULL)
            self.loop.quit()
        elif message.type == Gst.MessageType.STATE_CHANGED:
            old, new, pending = message.parse_state_changed()
            if new == Gst.State.PLAYING:
                Gst.debug_bin_to_dot_file(self.pipeline, 0, "screencast")
        elif message.type == Gst.MessageType.ERROR:
            gerror, debug_message = message.parse_error()
            print(f"{gerror}\n{debug_message}")
            self.loop.quit()

    def mouse_motion_cb(self, widget, event):
        mouse_x, mouse_y = self.window_to_video_coordinates(event.window, event.x, event.y)
        overlay_w, overlay_h = self.get_overlay_resolution()
        self.overlay_pad.set_property("xpos", mouse_x - (overlay_w / 2))
        self.overlay_pad.set_property("ypos", mouse_y - (overlay_h / 2))

    def scroll_cb(self, widget, event):
        if event.direction == Gdk.ScrollDirection.UP:
            f = 1.1
        elif event.direction == Gdk.ScrollDirection.DOWN:
            f = 0.9
        else:
            return True
        
        overlay_w, overlay_h = self.get_overlay_resolution()
        w, h = int(overlay_w * f), int(overlay_h * f)
        c = Gst.Caps.from_string(f"video/x-raw,width={w},height={h}")
        self.overlay_caps.set_property("caps", c)
        return True

    def signal_cb(self, sig, frame):
        self.pipeline.send_event(Gst.Event.new_eos())

    def get_overlay_resolution(self):
        return get_res_form_caps(self.mixer.get_static_pad("sink_1").get_current_caps())

    def get_total_resolution(self):
        return get_res_form_caps(self.video_sink.get_static_pad("sink").get_current_caps())

    def window_to_video_coordinates(self, window, x, y):
        win_w, win_h = window.get_width(), window.get_height()
        vid_w, vid_h = self.get_total_resolution()
        return int(x * vid_w / win_w), int(y * vid_h / win_h)

    def start(self):
        self.pipeline.set_state(Gst.State.PLAYING)
        self.loop.run()

if __name__ == "__main__":
    ScreenCast(sys.argv).start()
