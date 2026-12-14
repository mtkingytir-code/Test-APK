
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class TestApp(App):

    def build(self):
        self.counter = 0

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        self.label = Label(
            text="Hello! Kivy is working.",
            font_size=22
        )

        button = Button(
            text="Click me!",
            font_size=24
        )

        button.bind(on_press=self.add_number)

        layout.add_widget(self.label)
        layout.add_widget(button)

        return layout

    def add_number(self, instance):
        self.counter += 1
        self.label.text = f"Count: {self.counter}"


if __name__ == "__main__":
    TestApp().run()
