import os

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.lang import Builder

from kivy.core.audio import SoundLoader # para trabajar con audio

#FOLDER_MUSICA = os.path.expanduser("~\\Music")  # Cambia esto a la ruta de tu carpeta de música

#FOLDER_MUSICA = "C:\\Users\\Dell\\Music"  # Ruta directa a la carpeta de música (en caso de que no funcione la anterior)

FOLDER_MUSICA = "C:\\Users\\Dell\\Music"


class MusicApp(App):
    def build(self):

        self.label = Label(text="Reproductor de música")

        return self.label

class MusicPlayerApp(App):
    def build(self):

        self.sound = None  # Variable para almacenar el sonido cargado

        main_layout = BoxLayout(
            orientation='vertical', 
            padding=20,
            spacing=10)

        self.label_selec = Label(
            text="Selecciona una canción",
            size_hint=(1, None),
            height=40,)

        scroll_view = ScrollView(size_hint=(1, 1)) # para desplazarnos en la vista

        layout_canciones = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None) # inicialmente height=None

        # queremos que el layout se ajuste al número de canciones: modificamos height
        layout_canciones.bind(minimum_height=layout_canciones.setter('height'))

        # variable para checar si encontramos archivos de música
        found = False

        for file in os.listdir(FOLDER_MUSICA):
            if file.endswith(".mp3") or file.endswith(".wav"): 
                found = True
                print(f"Archivo de música encontrado: {file}")

                # si encuentra un archivo de música, crea un botón para esa canción
                btn = Button(
                    text=file,
                    size_hint_y=None,
                    height=30,
                    background_color=(0.2, 0.6, 0.8, 1))
                
                btn.bind(on_press=self.play_song)
                layout_canciones.add_widget(btn)


        if not found:
            # si no se encontraron canciones, muestra un mensaje
            no_music_label = Label(
                text="No se encontraron canciones en la carpeta especificada.",
                size_hint=(1, None),
                height=10)
            layout_canciones.add_widget(no_music_label)

        # Si sí se encontraron canciones, agrega todos los botones al layout principal
        scroll_view.add_widget(layout_canciones) # canciones al scrollview
        main_layout.add_widget(self.label_selec) # botones de selección
        main_layout.add_widget(scroll_view) # scrollview al layout principal

        # crear botón de pausa
        pause_button = Button(
            text="Pausar",
            size_hint=(1, None),
            height=40,
            background_color=(0.8, 0.2, 0.2, 1)) # en color rojo

        pause_button.bind(on_press=self.pause_song) # asociar función de pausa al botón
        main_layout.add_widget(pause_button) # agregar botón de pausa

        return main_layout

    def play_song(self, instance):
            
            if self.sound:
                self.sound.stop()  # Detener cualquier canción que esté sonando
            
            song_path = os.path.join(FOLDER_MUSICA, instance.text)
            self.sound = SoundLoader.load(song_path)

            # Reproduce la canción seleccionada
            if self.sound:
                self.sound.play()
                # cambiar el texto del label para mostrar la canción que se está reproduciendo
                self.label_selec.text = f"Reproduciendo: {instance.text}"
            else:
                self.label_selec.text = "Error al cargar la canción."
        
    def pause_song(self, instance):
        if self.sound:
            if self.sound.state == 'play':
                self.sound.stop()  # Pausar la canción
                self.label_selec.text = "Canción pausada."
            else:
                self.sound.play()  # Reanudar la canción
                self.label_selec.text = "Reproduciendo: " + os.path.basename(self.sound.source)
        else:
            self.label_selec.text = "No hay canción reproduciéndose."

MusicPlayerApp().run()

#MusicApp().run()