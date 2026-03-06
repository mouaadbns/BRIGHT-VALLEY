from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.properties import NumericProperty, StringProperty, ListProperty
from kivymd.uix.boxlayout import MDBoxLayout

KV = '''
<QuizQuestion>:
    orientation: "vertical"
    size_hint_y: None
    height: self.minimum_height
    spacing: "10dp"
    padding: "15dp"
    md_bg_color: 0.96, 0.96, 0.96, 1
    radius: [10]

    MDLabel:
        text: root.question_text
        halign: "center"
        theme_text_color: "Primary"
        font_style: "H6"
        size_hint_y: None
        height: self.texture_size[1] + dp(10)

    MDBoxLayout:
        id: options_box
        orientation: "vertical"
        spacing: "10dp"
        adaptive_height: True
        size_hint_y: None
        height: self.minimum_height
        pos_hint: {"center_x": 0.5}  # center container horizontally

        MDRectangleFlatButton:
            text: "Option 1"
            size_hint_x: None
            width: dp(220)
            pos_hint: {"center_x": 0.5}
            md_bg_color: root.get_color(0)
            on_release: root.select_option(0)

        MDRectangleFlatButton:
            text: "Option 2"
            size_hint_x: None
            width: dp(220)
            pos_hint: {"center_x": 0.5}
            md_bg_color: root.get_color(1)
            on_release: root.select_option(1)

        MDRectangleFlatButton:
            text: "Option 3"
            size_hint_x: None
            width: dp(220)
            pos_hint: {"center_x": 0.5}
            md_bg_color: root.get_color(2)
            on_release: root.select_option(2)

MDScreen:
    name: "quiz_screen"
    MDBoxLayout:
        orientation: "vertical"

        ScrollView:
            MDBoxLayout:
                id: questions_container
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: "20dp"
                spacing: "25dp"

        MDRaisedButton:
            text: "Done"
            size_hint_x: None
            width: dp(200)
            pos_hint: {"center_x": 0.5}
            on_release: app.submit_quiz()
'''


class QuizQuestion(MDBoxLayout):
    question_text = StringProperty("")
    selected_index = NumericProperty(-1)
    option_colors = ListProperty([
        (0.9, 0.9, 0.9, 1),
        (0.9, 0.9, 0.9, 1),
        (0.9, 0.9, 0.9, 1),
    ])

    def select_option(self, index):
        """Handle selection of an option."""
        self.selected_index = index
        # Reset all colors to gray
        self.option_colors = [
            (0.9, 0.9, 0.9, 1),
            (0.9, 0.9, 0.9, 1),
            (0.9, 0.9, 0.9, 1),
        ]
        # Highlight selected button
        self.option_colors[index] = (0.2, 0.6, 1, 1)
        self.refresh_colors()

    def refresh_colors(self):
        """Update button colors vertically."""
        buttons = self.ids.options_box.children
        for i, btn in enumerate(reversed(buttons)):  # reversed to match order
            btn.md_bg_color = self.option_colors[i]

    def get_color(self, index):
        return self.option_colors[index]


class QuizApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        screen = Builder.load_string(KV)
        self.populate_questions(screen)
        return screen

    def populate_questions(self, screen):
        questions = [
            "How do you handle challenges?",
            "Do you enjoy teamwork?",
            "Are you confident in public speaking?",
            "Do you plan before taking action?",
            "Do you learn from your mistakes?",
            "How do you motivate others?",
            "Do you adapt easily to changes?",
            "Do you manage time efficiently?",
            "Do you stay calm under pressure?",
            "Do you take initiative in projects?"
        ]
        container = screen.ids.questions_container
        for q_text in questions:
            q_widget = QuizQuestion(question_text=q_text)
            container.add_widget(q_widget)

    def submit_quiz(self):
        """Calculate total points."""
        container = self.root.ids.questions_container
        total_score = 0
        for question in container.children:
            if question.selected_index >= 0:
                total_score += question.selected_index  # 0, 1, or 2
        from kivymd.uix.snackbar import Snackbar
        Snackbar(text=f"Your total score: {total_score}").open()


if __name__ == "__main__":
    QuizApp().run()
