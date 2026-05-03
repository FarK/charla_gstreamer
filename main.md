% GStreamer
% Carlos Falgueras García
% 07/05/26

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

## Dependencias

::::::::: {.columns}

::: {.column}
```sh
# Ubuntu
apt install -y \
  gstreamer1.0-tools \
  gstreamer1.0-plugins-base \
  gstreamer1.0-plugins-good \
  gstreamer1.0-plugins-bad \
  gstreamer1.0-plugins-ugly \
  python3-gst-1.0 \
  \
  gstreamer1.0-gtk3 \
  gstreamer1.0-pipewire \
  ;
```
:::

::: {.column}
```sh
# Arch
pacman -S \
  gstreamer \
  gst-plugins-base \
  gst-plugins-good \
  gst-plugins-bad \
  gst-plugins-ugly \
  gst-python \
  \
  gst-plugin-gtk \
  gst-plugin-pipewire \
  ;
```
:::

:::::::::

## Máquina virtual

TODO

## gst-launch-1.0

```sh
$ gst-launch-1.0 videotestsrc ! autovideosink
```

## C

```{.c include="scripts/c.c" startLine=7}
```

## Python

```{.python include="scripts/e01.py" startLine=3}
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

## Ejemplo

```{.sh include="scripts/e01.sh" startLine=3}
```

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

## Ejemplo

```{.sh include="scripts/e02.sh" startLine=3}
```

## Hilos

![hilos](hilos.png)\

## Ejemplo

```{.sh include="scripts/e03.sh" startLine=3}
```

## Estados

NULL --> READY --> PAUSED --> PLAYING

NULL <-- READY <-- PAUSED <-- PLAYING


![pipeline](pipeline.png)\

## Ejemplo

```{.sh include="scripts/e02.py" startLine=3}
```

## Comunicación

* Mensajes
* Eventos
* Consultas

\
![comm](comm.png)\

## Ejemplo

TODO

# Screencast

![comm](screencast0.png)\
![comm](screencast1.png)\

# ¿Preguntas?

# Bibliografía

* [GStreamer doc](https://gstreamer.freedesktop.org/documentation/)
* [gst-python examples](https://github.com/GStreamer/gst-python/tree/master/examples)
* [GTK doc](https://docs.gtk.org/gtk3/index.html)
* [GDK doc](https://docs.gtk.org/gdk3/index.html)
