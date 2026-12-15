from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDButton, MDButtonText, MDButtonIcon

''' TEMAS DE APLICACIÓN - COLOR SCHEME
Available options are: 'Red', 'Pink', 'Purple', 'DeepPurple', 'Indigo',
            'Blue', 'LightBlue', 'Cyan', 'Teal', 'Green', 'LightGreen', 'Lime',
            'Yellow', 'Amber', 'Orange', 'DeepOrange', 'Brown', 'Gray', 'BlueGray'.
'''

class MainApp(MDApp):
    def build(self):

        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        self.theme_cls.theme_style_switch_animation = True

        #return MDLabel(text="¡Hola, KivyMD!", halign="center")

        return (
            MDScreen(
                MDButton(
                    MDButtonText(
                        text="¡Hola, KivyMD!",
                    ),
                    MDButtonIcon(
                        icon="language-python",
                    ),
                    pos_hint={"center_x": 0.5, "center_y": 0.5},
                    style="elevated",
                    on_release=self.switch_theme_style,
                )
            )
        )

    def on_start(self):
        def on_start(*args):
            print("Aplicación iniciada")
            self.root.md_bg_color = self.theme_cls.backgroundColor

    def switch_theme_style(self, *args):
        self.theme_cls.primary_palette = (
            "Orange" if self.theme_cls.primary_palette == "Blue" else "Blue"
        )
        self.theme_cls.theme_style = (
            "Dark" if self.theme_cls.theme_style == "Light" else "Light"
        )
        print(f"Estilo de tema cambiado a: {self.theme_cls.theme_style}")
        #self.root.get_ids().label.text = (
         #   "Tema oscuro" if self.theme_cls.theme_style == "Dark" else "Tema claro"
        #)
MainApp().run()