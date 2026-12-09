# Lista de elementos que se pueden agregar a Kivy con diseño propio
# origen: app_kivy (proyecto Kody)

"""Tu panel: la lógica en Python. El diseño está en panel.kv (en esta misma carpeta).

Cómo se conectan las dos partes:

    panel.kv                                 panel.py
    ------------------------------------     ------------------------------------
    <TemplatePanel>:                         class TemplatePanel(PanelScreen):
        Label:                                   count = NumericProperty(0)
            text: str(root.count)                def add(self, amount): ...
        PillButton:
            on_release: root.add(1)

  * `<TemplatePanel>:` en el .kv tiene el MISMO nombre que la clase de Python.
  * `root` es tu panel: desde el .kv puedes leer sus Properties (root.count) y llamar a
    sus métodos (root.add(1)).
  * Todo lo que escribas dentro de `<TemplatePanel>:` aparece en tu panel, debajo de la
    barra superior. Cuando una Property cambia, el .kv se actualiza SOLO.
"""

from kivy.app import App
from kivy.properties import ColorProperty, ListProperty, NumericProperty, StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder

from hub import theme
from hub import widgets

# Importing hub.widgets loads its KV rules and registers Heading, Card, PillButton,
# Swatch and the other reusable widgets used by MyTemplate.kv.

# Colores que se pueden elegir en el panel de ejemplo.
PALETTE = ["#7C6CFF", "#FF5E8A", "#2FB8FF", "#34D399", "#FBBF24"]

class TemplateApp(BoxLayout):
    count = NumericProperty(0)
    palette = ListProperty(PALETTE)
    accent = ColorProperty(theme.ACCENT)
    author = StringProperty("Ingrid")

    def add(self, amount):
        """Suma (o resta) al contador y guarda el resultado para la próxima vez."""
        self.count = max(0, +self.count + amount)
        app = App.get_running_app()
        app.save("count", self.count)
        if self.count and self.count % 10 == 0:
            app.toast(f"¡Llegaste a {self.count}!")

    def set_color(self, hex_color):
        """Cambia el color de acento de TU panel (el resplandor de arriba y los botones)."""
        self.accent = theme.hx(hex_color)


class MyTemplateApp(App):
    def build(self):
        self.title = "Mi Plantilla"
        return TemplateApp(
            count=self.load("count", 0),
            palette=PALETTE,
            accent=theme.ACCENT,
            author="autor",
        )

    def load(self, key, default):
        """Carga un valor sencillo de configuración."""
        value = self.config.get("template", key, fallback=str(default))
        try:
            return int(value)
        except (TypeError, ValueError):
            return default

    def save(self, key, value):
        """Guarda un valor sencillo de configuración."""
        self.config.set("template", key, str(value))
        self.config.write()

    def toast(self, message):
        print(message)

    def build_config(self, config):
        config.add_section("template")
        config.set("template", "count", "0")


if __name__ == "__main__":
    MyTemplateApp().run()