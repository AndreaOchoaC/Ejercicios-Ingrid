from kivy.app import App
from kivy.properties import ColorProperty, ListProperty, NumericProperty, StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

# TEMA = [FONDO, LETRA, ENFASIS]

TEMA_VERDE = ["#062806", "#0E5C0E", "#5DC55D"]
TEMA_AZUL = ["#0C073C", "#2D3770", "#7876E7"]
TEMA_ROJO = ["#280612", "#5C0E20", "#C6335D"]

class MyBL(BoxLayout):
    def __init__(self, tema=TEMA_AZUL, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.padding = 20
        self.spacing = 10

        col_fondo = tema[0]
        col_texto = tema[1]
        col_acento = tema[2]

        label1 = Label(text="Mi etiqueta", color=col_texto)
        boton1 = Button(text="Botón", color=col_texto, background_color=col_fondo)
        self.add_widget(label1)
        self.add_widget(boton1)

class Inicio(BoxLayout):
    tema = TEMA_AZUL
    num_canciones = NumericProperty(0)
    num_albumes = NumericProperty(0)
    num_videos = NumericProperty(0)

    col_fondo = tema[0]
    col_texto = tema[1]
    col_acento = tema[2]

class MusicPlayerApp(App):
    def build(self):

        return Inicio()
    
if __name__ == "__main__":
    MusicPlayerApp().run()
