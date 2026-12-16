from kivy.app import App
from kivy.properties import ListProperty, NumericProperty, StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.utils import get_color_from_hex

import random

# TEMA = [FONDO, LETRA, ENFASIS]

TEMA_VERDE = ["#062806", "#0E5C0E", "#5DC55D"]
TEMA_AZUL = ["#0C073C", "#2D3770", "#7876E7"]
TEMA_ROJO = ["#280612", "#5C0E20", "#C6335D"]

TEMA_AMARILLO = ["#D5BC32", "#BE9E1C", "#FFF694"]

# Layout creado "a mano" en Python (sin usar .kv)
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

# Layouts creados con KVLanguage

class DarkBL(BoxLayout):
    tema = ListProperty(TEMA_AZUL)
    col_fondo = StringProperty(TEMA_AZUL[0])
    col_texto = StringProperty(TEMA_AZUL[1])
    col_acento = StringProperty(TEMA_AZUL[2])

    def __init__(self, tema=None, **kwargs):
        if tema is None:
            tema = TEMA_AZUL

        super().__init__(
            tema=tema,
            col_fondo=tema[0],
            col_texto=tema[1],
            col_acento=tema[2],
            **kwargs
        )

class Inicio(BoxLayout):
    tema = ListProperty(TEMA_AZUL)
    num_canciones = NumericProperty(0)
    num_albumes = NumericProperty(0)
    num_videos = NumericProperty(0)

    col_fondo = StringProperty(TEMA_AZUL[0])
    col_texto = StringProperty(TEMA_AZUL[1])
    col_acento = StringProperty(TEMA_AZUL[2])

    # definir cómo se configura cada instancia cuando se crea
    # para que se pueda pasar el tema como argumento
    # (cada instancia puede tener su propio tema, aunque por defecto sea TEMA_AZUL)
    def __init__(self, tema=TEMA_AZUL, **kwargs):
        super().__init__(
            tema=tema,
            col_fondo=tema[0],
            col_texto=tema[1],
            col_acento=tema[2],
            **kwargs
        )

    def elegir_tema(self, instance):
        if instance == self.btn_tema_azul:
            nuevo_tema = self.TEMA_AZUL   
        elif instance == self.btn_tema_verde:
            nuevo_tema = self.TEMA_VERDE
        elif instance == self.btn_tema_rojo:
            nuevo_tema = self.TEMA_ROJO

        if nuevo_tema != self.tema:
            tema = nuevo_tema

        print(f"Tema cambiado a: {nuevo_tema}")

    def cambiar_azul(self, instance):
        nuevo_tema = TEMA_AZUL
        self.tema = nuevo_tema
        self.col_fondo = nuevo_tema[0]
        self.col_texto = nuevo_tema[1]
        self.col_acento = nuevo_tema[2]

        print(f"Tema cambiado a: {nuevo_tema}")

    def cambiar_verde(self, instance):
        nuevo_tema = TEMA_VERDE
        self.tema = nuevo_tema
        self.col_fondo = nuevo_tema[0]
        self.col_texto = nuevo_tema[1]
        self.col_acento = nuevo_tema[2]
        
        print(f"Tema cambiado a: {nuevo_tema}")

    def cambiar_rojo(self, instance):
        nuevo_tema = TEMA_ROJO
        self.tema = nuevo_tema
        self.col_fondo = nuevo_tema[0]
        self.col_texto = nuevo_tema[1]
        self.col_acento = nuevo_tema[2]
        
        print(f"Tema cambiado a: {nuevo_tema}")

    def cambiar_tema(self, instance):
        nuevo_tema = random.choice([TEMA_VERDE, TEMA_AZUL, TEMA_ROJO])
        if nuevo_tema == self.tema:
            # si el tema elegido es el mismo que el actual, elige otro
            temas_disponibles = [TEMA_VERDE, TEMA_AZUL, TEMA_ROJO]
            temas_disponibles.remove(self.tema)
            nuevo_tema = random.choice(temas_disponibles)

        self.tema = nuevo_tema
        self.col_fondo = nuevo_tema[0]
        self.col_texto = nuevo_tema[1]
        self.col_acento = nuevo_tema[2]


    

class MusicPlayerApp(App):
    def build(self):

        return Inicio(tema=TEMA_AMARILLO)
    
if __name__ == "__main__":
    MusicPlayerApp().run()
