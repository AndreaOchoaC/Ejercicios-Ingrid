from kivy.lang import Builder

from kivymd.app import MDApp

from kivy.uix.label import Label

KV = '''
MDScreen:
    #md_bg_color: self.theme_cls.backgroundColor

    md_bg_color: "gray"

    MDCard:
        orientation: "vertical"
        padding: 0, 0, 0 , "36dp"
        spacing: "12dp"
        size_hint: 0.75, 0.75
        style: "elevated"
        pos_hint: {"center_x": .5, "center_y": .5}

        MDLabel:
            text: "Tema: {}".format(app.theme_cls.theme_style)
            halign: "center"
            valign: "center"
            bold: True
            font_style: "Display"
            role: "small"

        MDButton:
            on_release: app.switch_theme_style()
            pos_hint: {"center_x": .5}
            style: "outlined"

            MDButtonText:
                text: "Cambiar tema"
            MDButtonIcon:
                icon: "theme-light-dark"

        MDButton:
            pos_hint: {"center_x": 0.5}
            style: "filled"
            theme_bg_color: "Custom"
            md_bg_color: app.theme_cls.primaryContainerColor
            MDButtonText:
                text: "primary_container"
        
        MDButton:
            pos_hint: {"center_x": 0.5}
            style: "filled"
            theme_bg_color: "Custom"
            md_bg_color: app.theme_cls.secondaryContainerColor
            MDButtonText:
                text: "secondary_container"

        MDButton:
            pos_hint: {"center_x": 0.5}
            style: "filled"
            theme_bg_color: "Custom"
            md_bg_color: app.theme_cls.primaryColor
            MDButtonText:
                text: "primary_color"
        
        MDButton:
            pos_hint: {"center_x": 0.5}
            style: "filled"
            theme_bg_color: "Custom"
            md_bg_color: app.theme_cls.secondaryColor
            MDButtonText:
                text: "secondary_color"

        MDButton:
            pos_hint: {"center_x": 0.5}
            style: "filled"
            theme_bg_color: "Custom"
            md_bg_color: app.theme_cls.inversePrimaryColor
            MDButtonText:
                text: "inverse_primary"
        
'''


class Example(MDApp):
    def build(self):
        self.theme_cls.theme_style_switch_animation = True
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"

        return Builder.load_string(KV)

    def switch_theme_style(self):
        self.theme_cls.primary_palette = (
            "Teal" if self.theme_cls.primary_palette == "Blue" else "Blue"
        )
        self.theme_cls.theme_style = (
            "Dark" if self.theme_cls.theme_style == "Light" else "Light"
        )

        print(f"Estilo de tema cambiado a: {self.theme_cls.theme_style}")
        print(f"Paleta de tema cambiada a: {self.theme_cls.primary_palette}")


Example().run()