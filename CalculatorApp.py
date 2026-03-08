from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class CalculatorApp(App):

    def build(self):

        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.num1 = TextInput(hint_text="Enter First Number", multiline=False)
        self.num2 = TextInput(hint_text="Enter Second Number", multiline=False)

        self.result = Label(text="Result: ")

        btn_add = Button(text="Add")
        btn_sub = Button(text="Subtract")
        btn_mul = Button(text="Multiply")
        btn_div = Button(text="Divide")

        btn_add.bind(on_press=self.add)
        btn_sub.bind(on_press=self.subtract)
        btn_mul.bind(on_press=self.multiply)
        btn_div.bind(on_press=self.divide)

        layout.add_widget(self.num1)
        layout.add_widget(self.num2)
        layout.add_widget(btn_add)
        layout.add_widget(btn_sub)
        layout.add_widget(btn_mul)
        layout.add_widget(btn_div)
        layout.add_widget(self.result)

        return layout

    def add(self, instance):
        a = float(self.num1.text)
        b = float(self.num2.text)
        self.result.text = "Result: " + str(a + b)

    def subtract(self, instance):
        a = float(self.num1.text)
        b = float(self.num2.text)
        self.result.text = "Result: " + str(a - b)

    def multiply(self, instance):
        a = float(self.num1.text)
        b = float(self.num2.text)
        self.result.text = "Result: " + str(a * b)

    def divide(self, instance):
        a = float(self.num1.text)
        b = float(self.num2.text)
        self.result.text = "Result: " + str(a / b)

CalculatorApp().run()
