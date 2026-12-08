# Cambiar el diseño de la App

## En theme.py

**BG**	Fondo general	`BG = hx("#0B1020")`

**BG_TOP**	Parte superior del fondo    BG_TOP = hx("#172554")

**SURFACE**	Fondo de tarjetas	SURFACE = hx("#1E293B")

**SURFACE_HI**	Botones secundarios y elementos elevados	SURFACE_HI = hx("#334155")

**HAIRLINE**	Bordes finos	HAIRLINE = (1, 1, 1, 0.12)

**TEXT**	Texto principal	TEXT = hx("#FFFFFF")

**TEXT_2**	Texto secundario de lectura	TEXT_2 = hx("#CBD5E1")

**MUTED**	Texto apagado	MUTED = hx("#94A3B8")

**FAINT**   Texto muy tenue	FAINT = hx("#64748B")

**ACCENT**	Color principal	ACCENT = hx("#7C6CFF")

**ACCENT_2**	Color secundario o degradado	ACCENT_2 = hx("#4B8DFF")

**SUCCESS**	Estados correctos	SUCCESS = hx("#34D399")

**WARNING**	Advertencias	WARNING = hx("#FBBF24")

**DANGER**	Errores o peligros	DANGER = hx("#F87171")

**AURORA**	Colores animados del fondo	AURORA = (hx("#7C6CFF"), hx("#2FB8FF"), hx("#FF5E9A"))

* Todos deben ser colores RGBA, es decir, cuatro valores entre 0 y 1. Se recomienda usar hx("#RRGGBB"):

## En el archivo principal (Diseño de App.py)

palette: lista de colores que aparecen en los botones de selección.

count: valor inicial y actual del contador.

accent: color dinámico del panel.

author: nombre mostrado en el título.

Ejemplo:

* ACCENT cambia el tema general, mientras que accent es la propiedad activa del panel y puede cambiar individualmente al pulsar un color de palette.

## Cómo crear tu propio tema en Kivy
<https://www.youtube.com/watch?v=f4y1sMZKbk0>