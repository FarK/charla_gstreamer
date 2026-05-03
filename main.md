% GStreamer
% Carlos Falgueras García
% 10/11/23

## ¿Qué es GStreamer?

* Framework para desarrollar aplicaciones multimedia
* Core + muchos plugins
* El core manipula "flujos de datos" (_media agnostic_)

![framework](framework.png){.center height=60%}\

## ¿Para qué se usa?

::::::::: {.columns}

::: {.column align=center}
* Reproductores multimedia
* Editores de video y/o audio
* Transmisión de video y/o audio
* [De,Trans]Codificación
* ...
:::

::: {.column align=center width=40%}
![apps](apps.png)\
:::

:::::::::

# ¿Cómo se usa?

## gst-launch-1.0

```sh
$ gst-launch-1.0 videotestsrc ! ximagesink
```

## C

```c
#include <stdio.h>
#include <gst/gst.h>

void main() {
  GstElement *pipeline;

  gst_init(NULL, NULL);

  pipeline =
    gst_parse_launch("videotestsrc ! ximagesink", NULL);

  gst_element_set_state(pipeline, GST_STATE_PLAYING);
  getchar();
  gst_object_unref(pipeline);
}
```

## Python

```python
import sys
import gi
gi.require_version('Gst', '1.0')
from gi.repository import Gst

Gst.init([])
pipeline = Gst.parse_launch("videotestsrc ! ximagesink")
pipeline.set_state(Gst.State.PLAYING)
sys.stdin.read(1)
```

# ¿Cómo funciona?

## Objetos principales

* Pipeline
* Element
* Pad
* Buffer

![pipeline](pipeline.png)\

## Estructura

::::::::: {.columns}
::: {.column}
Jerarquía de clases:

* Pads
* Element
  * Bin
    * Pipeline
:::
::: {.column}
Jerarquía del pipeline:

* Pipeline
  * Bins / Elements
    * Pads
:::
:::::::::

![pipeline](pipeline.png)\

## Capacidades (caps)

```
sink:
    video/x-raw:
         format: { I420, RGB, NV12, GRAY8 }
src:
    video/x-h264:
      stream-format: { (string)avc, (string)byte-stream }
```

![caps](caps.png)\

## Hilos

![hilos](hilos.png)\

## Comunicación

* Mensajes
* Eventos
* Consultas

\
![comm](comm.png)\

## Estados

NULL --> READY --> PAUSED --> PLAYING

NULL <-- READY <-- PAUSED <-- PLAYING


![pipeline](pipeline.png)\

# ¿Preguntas?

# Bibliografía

* [GStreamer doc](https://gstreamer.freedesktop.org/documentation/)
* [gst-python examples](https://github.com/GStreamer/gst-python/tree/master/examples)
* [GTK doc](https://docs.gtk.org/gtk3/index.html)
* [GDK doc](https://docs.gtk.org/gdk3/index.html)
