# Reproductor de música en Kivy

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

class reproductorMusica(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = 20
        self.spacing = 10

        titulo = Label(text="Reproductor de Música", font_size=28, bold=True,
               color=(1, 1, 1, 1))

        self.add_widget(titulo)

        self.entrada = TextInput(
            hint_text="Nombre de la canción",
            multiline=False,
            font_size=22,
            padding=10,
            background_color=(0.2, 0.2, 0.2, 1),
            foreground_color=(1, 1, 1, 1),
            hint_text_color=(0.6, 0.6, 0.7, 1),
            cursor_color=(1, 1, 1, 1),
        )
        self.add_widget(self.entrada)

        boton = Button(text="Reproducir")
        boton.bind(on_press=self.reproducir)
        self.add_widget(boton)

        self.resultado = Label(text="Resultado: ---", font_size=22)
        self.add_widget(self.resultado)

    def reproducir(self, instancia):
        cancion = self.entrada.text
        if cancion:
            self.resultado.text = f"Reproduciendo: {cancion}"
        else:
            self.resultado.text = "Ingresa el nombre de una canción"

if __name__ == "__main__":
    class ReproductorApp(App):
        def build(self):
            self.title = "Reproductor de Música"
            return reproductorMusica()

    ReproductorApp().run()

