from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window

KV = """
MDScreen:
    MDBoxLayout:
        orientation: "vertical"
        padding: dp(10)
        spacing: dp(10)

        # Display area with responsive sizing
        MDCard:
            size_hint_y: 0.25
            md_bg_color: 0.15, 0.15, 0.15, 1
            elevation: 4
            padding: dp(15)

            MDLabel:
                id: display
                text: "0"
                halign: "right"
                valign: "middle"
                font_size: sp(max(36, min(root.width * 0.08, 64)))
                markup: True

        # Button grid with responsive sizing
        GridLayout:
            cols: 4
            spacing: dp(8)
            size_hint_y: 0.75
            padding: dp(5)

            # Row 1
            MDRaisedButton:
                text: "C"
                on_release: app.clear()
                md_bg_color: 0.9, 0.2, 0.2, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "⌫"
                on_release: app.backspace()
                md_bg_color: 0.3, 0.3, 0.3, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "%"
                on_release: app.append_operator("%")
                md_bg_color: 0.3, 0.3, 0.3, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "÷"
                on_release: app.append_operator("/")
                md_bg_color: 1, 0.6, 0, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            # Row 2
            MDRaisedButton:
                text: "7"
                on_release: app.append_number("7")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "8"
                on_release: app.append_number("8")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "9"
                on_release: app.append_number("9")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "×"
                on_release: app.append_operator("*")
                md_bg_color: 1, 0.6, 0, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            # Row 3
            MDRaisedButton:
                text: "4"
                on_release: app.append_number("4")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "5"
                on_release: app.append_number("5")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "6"
                on_release: app.append_number("6")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "-"
                on_release: app.append_operator("-")
                md_bg_color: 1, 0.6, 0, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            # Row 4
            MDRaisedButton:
                text: "1"
                on_release: app.append_number("1")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "2"
                on_release: app.append_number("2")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "3"
                on_release: app.append_number("3")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "+"
                on_release: app.append_operator("+")
                md_bg_color: 1, 0.6, 0, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            # Row 5
            MDRaisedButton:
                text: "+/-"
                on_release: app.toggle_sign()
                md_bg_color: 0.3, 0.3, 0.3, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "0"
                on_release: app.append_number("0")
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "."
                on_release: app.append_decimal()
                md_bg_color: 0.25, 0.25, 0.25, 1
                font_size: sp(max(16, min(root.width * 0.035, 24)))

            MDRaisedButton:
                text: "="
                on_release: app.calculate()
                md_bg_color: 1, 0.6, 0, 1
                font_size: sp(max(18, min(root.width * 0.04, 26)))
"""


class CalculatorApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        # Set minimum window size for better UX
        Window.minimum_width = 300
        Window.minimum_height = 400
        return Builder.load_string(KV)

    def append_number(self, number):
        """Append a number to the display"""
        current = self.root.ids.display.text
        if current == "0" or current == "Error":
            self.root.ids.display.text = number
        else:
            self.root.ids.display.text += number

    def append_operator(self, operator):
        """Append an operator to the display"""
        current = self.root.ids.display.text
        if current == "Error":
            self.root.ids.display.text = "0"
            return
        # Prevent multiple operators in a row
        if current and current[-1] not in "+-*/%":
            self.root.ids.display.text += operator

    def append_decimal(self):
        """Append a decimal point"""
        current = self.root.ids.display.text
        if current == "Error":
            self.root.ids.display.text = "0."
            return
        # Check if the last number already has a decimal
        parts = current.replace("+", " ").replace("-", " ").replace("*", " ").replace("/", " ").replace("%",
                                                                                                        " ").split()
        if parts and "." not in parts[-1]:
            self.root.ids.display.text += "."

    def clear(self):
        """Clear the display"""
        self.root.ids.display.text = "0"

    def backspace(self):
        """Remove the last character"""
        current = self.root.ids.display.text
        if len(current) > 1:
            self.root.ids.display.text = current[:-1]
        else:
            self.root.ids.display.text = "0"

    def toggle_sign(self):
        """Toggle between positive and negative"""
        current = self.root.ids.display.text
        try:
            if current != "0" and current != "Error":
                if current.startswith("-"):
                    self.root.ids.display.text = current[1:]
                else:
                    self.root.ids.display.text = "-" + current
        except:
            pass

    def calculate(self):
        """Evaluate the expression"""
        try:
            expression = self.root.ids.display.text
            # Replace visual operators with Python operators
            expression = expression.replace("×", "*").replace("÷", "/")
            result = eval(expression)
            # Format the result
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
            self.root.ids.display.text = str(result)
        except:
            self.root.ids.display.text = "Error"


if __name__ == "__main__":
    CalculatorApp().run()