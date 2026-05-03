#if 0
set -e
cc $(pkg-config --cflags --libs gstreamer-1.0) "$0" -o "$0.exe"
exec "$0.exe"
#endif

#include <stdio.h>
#include <gst/gst.h>

void main() {
  GstElement *pipeline;

  gst_init(NULL, NULL);

  pipeline =
    gst_parse_launch("videotestsrc ! autovideosink", NULL);

  gst_element_set_state(pipeline, GST_STATE_PLAYING);
  getchar();
  gst_object_unref(pipeline);
}
