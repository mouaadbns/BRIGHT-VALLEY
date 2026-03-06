
from kivy.config import Config
Config.set('graphics', 'width', '360')
Config.set('graphics', 'height', '640')


from kivy.clock import Clock
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivy.metrics import dp

from kivy.lang import Builder
from kivy.storage.jsonstore import JsonStore
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
from plyer import notification
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.snackbar import Snackbar
import webbrowser
import os
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from random import sample
from kivymd.uix.label import MDLabel
from kivymd.uix.selectioncontrol import MDCheckbox
from kivy.uix.boxlayout import BoxLayout
import random
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.boxlayout import MDBoxLayout
from kivy.properties import NumericProperty, StringProperty, ListProperty






class ImageButton(ButtonBehavior, Image):
    pass

class SplashScreen(MDScreen):
    pass

class AccEditScreen(MDScreen):
    pass

class AboutScreen(MDScreen):
    pass


class InfoScreen(MDScreen):
    pass


class MainScreen(MDScreen):
    pass


class InformationsScreen(MDScreen):
    pass



class L1(MDScreen):
    pass
class L2(MDScreen):
    pass
class L3(MDScreen):
    pass
class L4(MDScreen):
    pass


class Cm1(MDScreen):
    pass
class Cm2(MDScreen):
    pass
class Cm3(MDScreen):
    pass
class Cm4(MDScreen):
    pass


class Ct1(MDScreen):
    pass
class Ct2(MDScreen):
    pass
class Ct3(MDScreen):
    pass
class Ct4(MDScreen):
    pass

class Cr1(MDScreen):
    pass
class Cr2(MDScreen):
    pass
class Cr3(MDScreen):
    pass
class Cr4(MDScreen):
    pass



class QuizQuestion(MDBoxLayout):
    question_text = StringProperty("")
    options = ListProperty([])
    selected_index = NumericProperty(-1)
    option_colors = ListProperty([
        (0.9, 0.9, 0.9, 1),
        (0.9, 0.9, 0.9, 1),
        (0.9, 0.9, 0.9, 1),
    ])
    points = ListProperty([0, 0, 0])

    def select_option(self, index):
        self.selected_index = index
        self.option_colors = [(0.9, 0.9, 0.9, 1)] * 3
        self.option_colors[index] = (0.2, 0.6, 1, 0.5)
        self.refresh_colors()

    def refresh_colors(self):
        buttons = self.ids.options_box.children
        for i, btn in enumerate(reversed(buttons)):
            btn.md_bg_color = self.option_colors[i]

    def get_color(self, index):
        return self.option_colors[index]




class MyApp(MDApp):
    store = JsonStore("user_data.json")
    # Default button colors
    selected_gender = None
    male_color = (0.6, 0.6, 0.6, 1)
    female_color = (0.6, 0.6, 0.6, 1)
#############################################################
#############################################################
        # ----------------------------------------------------
    # QUIZ DATA FOR ALL SKILLS (each with 20 questions)
    # ----------------------------------------------------
    quiz_data = {
        "leadership": [
            {"q": "A good leader mainly focuses on…",
             "options": [("Guiding and motivating the team toward goals", 7),
                         ("Setting rules without explanation", 3),
                         ("Avoiding difficult choices", 0)]},
            {"q": "Which of these best shows integrity in leadership?",
             "options": [("Apologizing but not changing behavior", 3),
                         ("Ignoring feedback", 0),
                         ("Admitting mistakes and fixing them", 7)]},
            {"q": "A democratic leader is someone who…",
             "options": [("Lets everyone do whatever they want", 3),
                         ("Makes decisions without asking anyone", 0),
                         ("Involves the team in making decisions", 7)]},
            {"q": "A common obstacle to leadership is…",
             "options": [("Poor communication with the team", 7),
                         ("Listening carefully to others", 0),
                         ("Overconfidence in one’s abilities", 3)]},
            {"q": "A servant leader mainly focuses on…",
             "options": [("Serving and supporting others", 7),
                         ("Helping others but forgetting their own goals", 3),
                         ("Showing authority over the team", 0)]},
            {"q": "A transformational leader is known for…",
             "options": [("Inspiring others to grow and change", 7),
                         ("Avoiding any kind of innovation", 0),
                         ("Setting high expectations for everyone", 3)]},
            {"q": "Effective leadership requires…",
             "options": [("Confidence, empathy, and clear vision", 7),
                         ("Aggressiveness and control", 0),
                         ("Discipline without understanding others", 3)]},
            {"q": "What makes a person a good leader?",
             "options": [("Being the loudest in the room", 0),
                         ("The ability to inspire trust and cooperation", 7),
                         ("Having strong opinions on everything", 3)]},
            {"q": "A laissez-faire leader usually…",
             "options": [("Avoids responsibility completely", 0),
                         ("Gives freedom and minimal interference", 7),
                         ("Trusts the team but provides light guidance", 3)]},
            {"q": "Which of the following shows poor leadership?",
             "options": [("Motivating teammates to work together", 0),
                         ("Taking credit for others’ work", 7),
                         ("Giving unclear instructions", 3)]},
            {"q": "A leader should handle mistakes by…",
             "options": [("Admitting and learning from them", 7),
                         ("Blaming others immediately", 0),
                         ("Discussing them with the team", 3)]},
            {"q": "A visionary leader always…",
             "options": [("Works only on short-term tasks", 0),
                         ("Encourages creativity in the team", 3),
                         ("Focuses on long-term goals and purpose", 7)]},
            {"q": "A team is more likely to follow a leader who…",
             "options": [("Commands without listening", 0),
                         ("Leads by example and respects others", 7),
                         ("Tries to please everyone all the time", 3)]},
            {"q": "Which statement best describes leadership?",
             "options": [("Inspiring others to reach shared goals", 7),
                         ("Forcing people to follow your plan", 0),
                         ("Helping others but avoiding decisions", 3)]},
            {"q": "During a crisis, a strong leader should…",
             "options": [("Ask for advice from the team before acting", 3),
                         ("Stay calm and make clear decisions", 7),
                         ("Panic and stop leading", 0)]},
            {"q": "A confident leader usually…",
             "options": [("Thinks they are always right", 0),
                         ("Takes time to reflect before deciding", 3),
                         ("Makes decisions and accepts responsibility", 7)]},
            {"q": "The best way to earn respect as a leader is to…",
             "options": [("Punish mistakes harshly", 0),
                         ("Support others even when they disagree", 3),
                         ("Be fair, consistent, and honest", 7)]},
            {"q": "Good leaders deal with conflicts by…",
             "options": [("Encouraging open communication", 7),
                         ("Listening to both sides before deciding", 3),
                         ("Ignoring the problem completely", 0)]},
            {"q": "Which of the following is a leadership obstacle?",
             "options": [("Poor time management", 3),
                         ("Taking responsibility for the team", 0),
                         ("Overconfidence and lack of empathy", 7)]},
            {"q": "The main difference between a boss and a leader is…",
             "options": [("A boss listens; a leader avoids feedback", 0),
                         ("A boss commands; a leader inspires", 7),
                         ("A boss manages tasks; a leader motivates people", 3)]},
        ],

        "communication": [
            {"q": "Communication mainly means…",
             "options": [("Sending messages without caring for understanding", 0),
                         ("Exchanging ideas, feelings, and information", 7),
                         ("Talking to others without listening", 3)]},
            {"q": "Which of the following is not an element of communication?",
             "options": [("Vision", 0),
                         ("Message", 7),
                         ("Sender", 3)]},
            {"q": "The 'channel' in communication refers to…",
             "options": [("The noise in the environment", 0),
                         ("The person who receives the message", 3),
                         ("The medium used to send the message", 7)]},
            {"q": "Feedback helps the sender…",
             "options": [("Repeat the same message many times", 3),
                         ("Ignore the receiver’s reaction", 0),
                         ("Know if the message was understood correctly", 7)]},
            {"q": "Nonverbal communication includes…",
             "options": [("Writing an email", 3),
                         ("Gestures and facial expressions", 7),
                         ("Reading a newspaper", 0)]},
            {"q": "A communication barrier happens when…",
             "options": [("Both people understand each other clearly", 0),
                         ("Language or emotions block understanding", 7),
                         ("The sender speaks too quickly", 3)]},
            {"q": "Which example shows verbal communication?",
             "options": [("Giving a presentation", 7),
                         ("Smiling at a friend", 3),
                         ("Sending a drawing", 0)]},
            {"q": "A receiver in communication is…",
             "options": [("The one who blocks the message", 0),
                         ("The one who interprets the message", 7),
                         ("The one who creates the message", 3)]},
            {"q": "A dominant communicator usually…",
             "options": [("Speaks too quietly to be heard", 0),
                         ("Avoids giving opinions", 3),
                         ("Focuses on tasks and decisions", 7)]},
            {"q": "Noise in communication means…",
             "options": [("Background sounds in a room", 3),
                         ("Good feedback from the receiver", 0),
                         ("Anything that blocks or distorts a message", 7)]},
            {"q": "Which situation shows a cultural barrier?",
             "options": [("Not using a microphone", 0),
                         ("Talking too fast", 3),
                         ("Misunderstanding a gesture", 7)]},
            {"q": "A good communicator should…",
             "options": [("Avoid asking questions", 0),
                         ("Speak clearly and listen actively", 7),
                         ("Talk more than everyone else", 3)]},
            {"q": "Written communication includes…",
             "options": [("Talking on the phone", 3),
                         ("Sending an email or text message", 7),
                         ("Waving to a friend", 0)]},
            {"q": "A supportive communicator usually…",
             "options": [("Is friendly but avoids giving feedback", 3),
                         ("Ignores others’ emotions", 0),
                         ("Focuses on harmony and understanding", 7)]},
            {"q": "When the receiver gives feedback, it helps to…",
             "options": [("Improve understanding and reduce confusion", 7),
                         ("End the conversation quickly", 0),
                         ("Make the conversation longer", 3)]},
            {"q": "A technological barrier could be…",
             "options": [("Forgetting to greet the receiver", 0),
                         ("Using complex vocabulary", 3),
                         ("Poor internet connection", 7)]},
            {"q": "The message in communication is…",
             "options": [("The noise in the environment", 0),
                         ("The main idea or information shared", 7),
                         ("The person who receives the words", 3)]},
            {"q": "Which of the following helps improve communication?",
             "options": [("Speaking louder to dominate", 3),
                         ("Active listening and empathy", 7),
                         ("Ignoring the listener’s response", 0)]},
            {"q": "A perceptual barrier happens when…",
             "options": [("The message is clear and simple", 0),
                         ("We use slang words", 3),
                         ("We misjudge others based on our assumptions", 7)]},
            {"q": "The main goal of communication is to…",
             "options": [("Express yourself no matter what", 3),
                         ("Speak without listening", 0),
                         ("Create understanding between people", 7)]},
        ],

        "critical_thinking": [
            {"q": "Critical thinking mainly means…",
             "options": [("Analyzing and evaluating information logically", 7),
                         ("Memorizing facts without questioning", 0),
                         ("Accepting ideas without checking them", 3)]},
            {"q": "Which of these is part of critical thinking?",
             "options": [("Drawing logical conclusions from evidence", 7),
                         ("Repeating what others say", 0),
                         ("Asking thoughtful questions", 3)]},
            {"q": "A person using reflective thinking…",
             "options": [("Avoids reviewing their mistakes", 0),
                         ("Learns from past experiences", 7),
                         ("Thinks without analyzing results", 3)]},
            {"q": "Which action shows weak critical thinking?",
             "options": [("Believing something without evidence", 7),
                         ("Evaluating facts carefully", 3),
                         ("Asking for multiple opinions", 0)]},
            {"q": "One obstacle to critical thinking is…",
             "options": [("Emotional bias", 7),
                         ("Having too much information", 3),
                         ("Staying open to new ideas", 0)]},
            {"q": "To make fair decisions, a critical thinker should…",
             "options": [("Follow what friends say", 0),
                         ("Check facts from reliable sources", 7),
                         ("Guess based on feelings", 3)]},
            {"q": "Which of the following shows analytical thinking?",
             "options": [("Breaking down complex problems into smaller parts", 7),
                         ("Following steps without understanding", 3),
                         ("Refusing to look at details", 0)]},
            {"q": "What does inference mean in critical thinking?",
             "options": [("Drawing logical conclusions from given evidence", 7),
                         ("Guessing without proof", 3),
                         ("Repeating what’s already known", 0)]},
            {"q": "Which statement best describes evaluation?",
             "options": [("Checking whether information is reliable and valid", 7),
                         ("Ignoring the source of information", 0),
                         ("Trusting any information that sounds convincing", 3)]},
            {"q": "A strategic thinker usually…",
             "options": [("Plans actions for long-term goals", 7),
                         ("Avoids planning to stay flexible", 3),
                         ("Acts without considering results", 0)]},
            {"q": "When solving a problem, the first step is to…",
             "options": [("Understand and define the problem clearly", 7),
                         ("Look for quick guesses", 3),
                         ("Skip analysis and go to solutions", 0)]},
            {"q": "A critical thinker values…",
             "options": [("Clear reasoning over personal bias", 7),
                         ("Emotional reactions over facts", 0),
                         ("Opinions that match their own", 3)]},
            {"q": "Self-regulation in critical thinking means…",
             "options": [("Reflecting on your own thought process", 7),
                         ("Controlling emotions when judging ideas", 3),
                         ("Ignoring your mistakes completely", 0)]},
            {"q": "Which of these behaviors helps critical thinking?",
             "options": [("Asking why and how something works", 7),
                         ("Avoiding new information", 0),
                         ("Copying what others believe", 3)]},
            {"q": "What is an example of a logical fallacy?",
             "options": [("Making a conclusion without enough evidence", 7),
                         ("Checking sources before believing", 3),
                         ("Thinking carefully about consequences", 0)]},
            {"q": "To strengthen critical thinking, you should…",
             "options": [("Consider different perspectives", 7),
                         ("Stick to your first opinion always", 0),
                         ("Debate respectfully with others", 3)]},
            {"q": "A common obstacle to good reasoning is…",
             "options": [("Overgeneralizing from one example", 7),
                         ("Asking for proof before deciding", 3),
                         ("Evaluating both sides equally", 0)]},
            {"q": "A person with strong critical thinking skills usually…",
             "options": [("Makes informed, logical decisions", 7),
                         ("Avoids questioning authority", 3),
                         ("Acts only on emotions", 0)]},
            {"q": "Creative thinking and critical thinking are related because…",
             "options": [("Both involve generating and evaluating ideas", 7),
                         ("Both focus only on imagination", 3),
                         ("Neither uses evidence or logic", 0)]},
            {"q": "The ultimate goal of critical thinking is to…",
             "options": [("Make well-reasoned and fair judgments", 7),
                         ("Win every argument", 0),
                         ("Think independently and question wisely", 3)]},
        ],  # ← You’ll paste its 20 questions here
        "creativity": [
            {"q": "Creativity mainly means…",
             "options": [("Following others’ ideas carefully", 0),
                         ("Producing original and valuable ideas", 7),
                         ("Changing old ideas slightly", 3)]},
            {"q": "Which of the following is a key part of creativity?",
             "options": [("Curiosity and imagination", 7),
                         ("Doing the same routine repeatedly", 0),
                         ("Focusing only on logic", 3)]},
            {"q": "A creative thinker often…",
             "options": [("Asks unusual questions and explores possibilities", 7),
                         ("Waits for instructions before starting", 3),
                         ("Avoids taking risks", 0)]},
            {"q": "Which of these is an example of artistic creativity?",
             "options": [("Writing a song or painting", 7),
                         ("Designing a new phone", 3),
                         ("Solving a math equation", 0)]},
            {"q": "Entrepreneurial creativity is mostly about…",
             "options": [("Turning ideas into useful products or services", 7),
                         ("Writing stories or poems", 3),
                         ("Copying others’ business plans", 0)]},
            {"q": "A practical creative thinker…",
             "options": [("Finds new ways to solve everyday problems", 7),
                         ("Waits for someone else’s idea", 3),
                         ("Refuses to change their habits", 0)]},
            {"q": "Which behavior helps boost creativity?",
             "options": [("Exploring new experiences and hobbies", 7),
                         ("Avoiding new challenges", 0),
                         ("Copying others’ techniques", 3)]},
            {"q": "Creativity and innovation are connected because…",
             "options": [("Creativity generates ideas, innovation applies them", 7),
                         ("Innovation replaces creativity", 0),
                         ("Both only work in art fields", 3)]},
            {"q": "What is a common obstacle to creativity?",
             "options": [("Fear of being judged by others", 7),
                         ("Curiosity about new ideas", 3),
                         ("Trying different methods", 0)]},
            {"q": "Creative people usually…",
             "options": [("Think of multiple solutions for one problem", 7),
                         ("Focus on finding one correct answer", 3),
                         ("Avoid thinking differently", 0)]},
            {"q": "Risk-taking in creativity means…",
             "options": [("Trying new ideas even if they might fail", 7),
                         ("Ignoring all rules without reason", 3),
                         ("Refusing to share your ideas", 0)]},
            {"q": "Which of these best describes divergent thinking?",
             "options": [("Generating many possible ideas or answers", 7),
                         ("Sticking to one traditional solution", 3),
                         ("Memorizing facts and details", 0)]},
            {"q": "What does imagination allow creative people to do?",
             "options": [("Visualize new ideas or scenarios", 7),
                         ("Copy others’ thoughts and designs", 0),
                         ("Change existing ideas slightly", 3)]},
            {"q": "Flexibility in creativity means…",
             "options": [("Adapting and improving ideas when needed", 7),
                         ("Changing your opinion too often", 3),
                         ("Refusing to modify your plan", 0)]},
            {"q": "Which activity best encourages creativity?",
             "options": [("Brainstorming many ideas freely", 7),
                         ("Following strict instructions", 3),
                         ("Avoiding teamwork", 0)]},
            {"q": "To be creative, a person must…",
             "options": [("Be open to new perspectives", 7),
                         ("Wait for inspiration without acting", 3),
                         ("Avoid taking feedback", 0)]},
            {"q": "Scientific creativity can be seen when someone…",
             "options": [("Discovers a new solution or invention", 7),
                         ("Uses old experiments again", 3),
                         ("Ignores scientific rules", 0)]},
            {"q": "A creative mindset helps people…",
             "options": [("Think beyond limitations and find new paths", 7),
                         ("Repeat what’s already proven", 3),
                         ("Avoid questioning things", 0)]},
            {"q": "Creativity fails when…",
             "options": [("People fear mistakes or criticism", 7),
                         ("People take risks thoughtfully", 3),
                         ("People collaborate and share ideas", 0)]},
            {"q": "The main goal of creativity is to…",
             "options": [("Develop ideas that are both new and useful", 7),
                         ("Impress others with strange thoughts", 3),
                         ("Copy something in a different color", 0)]}


        ]          # ← And its 20 here
    }





#############################################################
#############################################################
    def start_quiz(self, skill_name):
            
            questions = self.quiz_data.get(skill_name, [])
            if not questions:
                print(f"No questions found for {skill_name}")
                return []
            return sample(questions, min(10, len(questions)))

#######################
    def update_all_progress_bars(self):
        """Update all progress bars in the main screen."""
        try:
            main = self.root.get_screen("main")
            main.ids.leadership_progress.value = self.get_skill_progress("leadership")
            main.ids.communication_progress.value = self.get_skill_progress("communication")
            main.ids.critical_progress.value = self.get_skill_progress("critical_thinking")
            main.ids.creativity_progress.value = self.get_skill_progress("creativity")
        except Exception as e:
            print("⚠️ Could not update progress bars:", e)


######################
    



    def load_quiz(self, skill_name):
        """Display a quiz using the test.py style layout."""
        from kivymd.uix.label import MDLabel
        screen_map = {
            "leadership": "L4",
            "communication": "Cm4",
            "critical_thinking": "Ct4",
            "creativity": "Cr4"
        }
        screen_id = screen_map[skill_name]
        screen = self.root.get_screen(screen_id)
        screen.clear_widgets()

        scroll = MDScrollView()
        layout = MDBoxLayout(orientation="vertical", padding="20dp", spacing="25dp",
                            size_hint_y=None)
        layout.bind(minimum_height=layout.setter("height"))

        # pick 10 random questions
        questions = random.sample(self.quiz_data[skill_name], 10)
        self.quiz_score = 0
        self.quiz_questions = []

        for q in questions:
            question_widget = QuizQuestion(question_text=q["q"], options=q["options"])
            layout.add_widget(question_widget)
            self.quiz_questions.append(question_widget)

        done_btn = MDRaisedButton(
            text="Done",
            size_hint_x=None,
            width="200dp",
            pos_hint={"center_x": 0.5},
            on_release=lambda x: self.finish_quiz(skill_name)
        )
        layout.add_widget(done_btn)

        scroll.add_widget(layout)
        screen.add_widget(scroll)



##############
    def update_total_progress_label(self):
        """Update the total progress label to show only the percentage (no text)."""
        try:
            main = self.root.get_screen("main")

            skills = ["leadership", "communication", "critical_thinking", "creativity"]
            total = sum(self.get_skill_progress(skill) for skill in skills)
            average = total / len(skills)

            # Only show the number (e.g. "50%")
            main.ids.total_progress_label.text = f"{average:.0f}%"
        except Exception as e:
            print("⚠️ Could not update total progress label:", e)

##############

    def finish_quiz(self, skill_name):
        """Handle quiz completion — reset to 30% and add best quiz result."""
        total_points = 0

        # ✅ Calculate quiz score (out of 70)
        for q in self.quiz_questions:
            if q.selected_index >= 0:
                total_points += q.options[q.selected_index][1]

        quiz_score = min(total_points, 70)

        # ✅ Get current stored progress
        current_progress = self.get_skill_progress(skill_name)

        # Separate the lesson part (always 30%)
        lesson_part = 30

        # ✅ Calculate new total progress
        new_total = lesson_part + quiz_score

        # ✅ If user already had more than lessons-only progress
        # then only update if the new quiz score is higher
        if current_progress > lesson_part:
            old_quiz_part = current_progress - lesson_part
            if quiz_score > old_quiz_part:
                self.save_skill_progress(skill_name, new_total)
                print(f"🔁 Better score! Updated {skill_name} progress to {new_total}%")
            else:
                print(f"⚠️ Lower score ignored. Current: {current_progress}%, New: {new_total}%")
        else:
            # First quiz attempt
            self.save_skill_progress(skill_name, new_total)
            print(f"✅ First quiz saved for {skill_name}: {new_total}%")

        # ✅ Show user a message
        from kivymd.uix.snackbar import Snackbar
        Snackbar(text=f"Quiz completed! You scored {quiz_score}%.").open()

        # ✅ Go back to main and refresh bars
        self.root.current = "main"
        self.update_all_progress_bars()




##########
    def mark_lesson_completed(self, lesson_id, skill_name):
        """Mark a lesson as completed (adds 10% progress only the first time)."""
        # Check existing completed lessons
        if self.store.exists("completed_lessons"):
            completed = self.store.get("completed_lessons")
        else:
            completed = {}

        # If this lesson was never completed before
        if lesson_id not in completed:
            completed[lesson_id] = True
            self.store.put("completed_lessons", **completed)
            self.add_skill_progress(skill_name, 10)
            print(f"✅ Lesson {lesson_id} completed for the first time (+10%).")
        else:
            print(f"⚠️ Lesson {lesson_id} already completed, no extra progress.")

##########################
    def get_skill_progress(self, skill_name):
        if self.store.exists("skill_progress"):
            progress_data = self.store.get("skill_progress")
            return progress_data.get(skill_name, 0)
        return 0

    def save_skill_progress(self, skill_name, percent):
        if self.store.exists("skill_progress"):
            progress_data = self.store.get("skill_progress")
        else:
            progress_data = {}

        progress_data[skill_name] = percent
        self.store.put("skill_progress", **progress_data)
        print(f"✅ Saved {skill_name} progress: {percent}%")
        self.update_all_progress_bars()
        self.update_total_progress_label()
        self.update_completed_skills_label()



    def add_skill_progress(self, skill_name, amount):
        current = self.get_skill_progress(skill_name)
        new_value = min(current + amount, 100)
        self.save_skill_progress(skill_name, new_value)
        print(f"📈 {skill_name.capitalize()} progress increased by {amount}%, now {new_value}%")
        self.update_all_progress_bars()
        self.update_total_progress_label()
        self.update_completed_skills_label()



#######################
    def update_completed_skills_label(self):
        """Show how many skills have reached 100%."""
        try:
            main = self.root.get_screen("main")

            skills = ["leadership", "communication", "critical_thinking", "creativity"]
            completed = sum(1 for skill in skills if self.get_skill_progress(skill) >= 100)

            main.ids.completed_skills_label.text = f"{completed} / {len(skills)}"
        except Exception as e:
            print("⚠️ Could not update completed skills label:", e)
####################################
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.theme_style = "Light"
        self.show_info = False
        return Builder.load_file("main.kv")
    
##########################
    def save_last_skill(self, skill_name):
        
        self.store.put("progress", last_skill=skill_name)
        print(f"✅ Saved last skill: {skill_name}")

#########################

    def continue_learning(self):
        
        if self.store.exists("progress"):
            last_skill = self.store.get("progress")["last_skill"]
            print(f"📚 Continuing at {last_skill}")
            self.root.current = last_skill
        else:
            Snackbar(text="No previous progress found. Start a skill first!").open()

##########################
    def save_last_skill(self, skill_name):
    
        self.store.put("progress", last_skill=skill_name)
        print(f"✅ Saved last skill: {skill_name}")

        # Update the label immediately
        main_screen = self.root.get_screen("main")
        main_screen.ids.last_skill_label.text = f"You stopped at: {self.get_skill_name(skill_name)}"
#######################


    def get_skill_name(self, skill_id):
        names = {
            "L1": "Leadership",
            "Cm1": "Communication",
            "Ct1": "Critical Thinking",
            "Cr1": "Creativity"
        }
        return names.get(skill_id, "Unknown Skill")

#######################
    def change_screen(self, screen_name, direction="left"):
        """Temporarily change transition direction, then reset to default."""
        # Temporarily set custom transition
        self.root.transition = SlideTransition(direction=direction)
        self.root.current = screen_name

        # Reset back to default right-slide transition
        self.root.transition = SlideTransition(direction="left")
    
############################



    def logout_user(self):
        """Deletes user data and returns to the InfoScreen."""
        # Delete the JSON file if it exists
        if os.path.exists("user_data.json"):
            os.remove("user_data.json")
            print("🗑️ User data deleted successfully.")
        else:
            print("⚠️ No user data file found.")
        
        # Reset stored data in memory
        self.selected_gender = None
        self.male_color = (0.6, 0.6, 0.6, 1)
        self.female_color = (0.6, 0.6, 0.6, 1)

        # Return to InfoScreen
        self.root.current = "info"
############################
    def open_website(self, url):
        """Open a website in the default browser."""
        webbrowser.open(url)

########################### 
    
    def open_language_menu(self, caller):
        menu_items = [
            {
                "viewclass": "OneLineListItem",
                "text": "English",
                "on_release": lambda x="English": self.set_language(x, caller),
            },
            {
                "viewclass": "OneLineListItem",
                "text": "Arabic",
                "on_release": lambda x="Arabic": self.set_language(x, caller),
            },
        ]

        self.language_menu = MDDropdownMenu(
            caller=caller,
            items=menu_items,
            width_mult=4,
            max_height=dp(100),
        )
        self.language_menu.open()

    def set_language(self, lang, caller):
        if lang == "English":
            caller.secondary_text = "English"
        elif lang == "Arabic":
            Snackbar(text="Arabic is not available yet").open()

        self.language_menu.dismiss()

#########################
    def open_theme_menu(self, caller):
        menu_items = [
            {
                "viewclass": "OneLineListItem",
                "text": "light",
                "on_release": lambda x="light": self.set_theme(x, caller),
            },
            {
                "viewclass": "OneLineListItem",
                "text": "dark",
                "on_release": lambda x="dark": self.set_theme(x, caller),
            },
        ]

        self.theme_menu = MDDropdownMenu(
            caller=caller,
            items=menu_items,
            width_mult=4,
            max_height=dp(100),
        )
        self.theme_menu.open()

    def set_theme(self, lang, caller):
        if lang == "light":
            caller.secondary_text = "light"
        elif lang == "dark":
            Snackbar(text="dark theme is not available yet").open()

        self.theme_menu.dismiss()


#####################




    def open_notf_menu(self, caller):
        menu_items = [
            {
                "viewclass": "OneLineListItem",
                "text": "on",
                "on_release": lambda x="on": self.set_toggle(x, caller),
            },
            {
                "viewclass": "OneLineListItem",
                "text": "off",
                "on_release": lambda x="off": self.set_toggle(x, caller),
            },
        ]

        self.menu = MDDropdownMenu(
            caller=caller,
            items=menu_items,
            width_mult=4,
            max_height=dp(100),
        )
        self.menu.open()


    def set_toggle(self, state, caller):
        """Updates the TwoLineIconListItem secondary text when menu item is selected."""
        caller.secondary_text = state.capitalize()
        print(f"Notification setting changed to: {state}")
        self.menu.dismiss()



    

    
    
    
    

        
    def SB(self):
        print('hello world')

    def notf(self):
        

        notification.notify(
            title='Start Learning 📘',
            message='Time to continue your progress!',
            app_name='Start Learning',
            timeout=5  # how many seconds before the notification disappears
        )


    def set_gender(self, gender):
        """Called when user clicks male/female buttons."""
        info_screen = self.root.get_screen("informations")
        male_btn = info_screen.ids.male_btn
        female_btn = info_screen.ids.female_btn
        
    


        # Update gender selection and button colors
        if gender == "male":
            self.selected_gender = "male"
            self.male_color = (0.18, 0.56, 1, 1)     # blue
            self.female_color = (0.6, 0.6, 0.6, 1)
        else:
            self.selected_gender = "female"
            self.female_color = (1, 0.3, 0.7, 1)     # pink
            self.male_color = (0.6, 0.6, 0.6, 1)

        male_btn.md_bg_color = self.male_color
        female_btn.md_bg_color = self.female_color

    def on_start(self):
        Clock.schedule_once(self.next_screen, 20)
        
        
        self.update_all_progress_bars()
        self.update_total_progress_label()
        self.update_completed_skills_label()

        if self.store.exists("user"):
            self.show_info = True
            user = self.store.get("user")
            print(f"👋 Welcome back, {user['name']}!")
            print(f"Your age: {user['age']}, Gender: {user['gender']}")
            main_screen = self.root.get_screen("main")
            main_screen.ids.welcome_label.text = f"Welcome {user['name']}!"

            if "age_value" in main_screen.ids:
                main_screen.ids.age_value.text = str(user["age"])
            if "age_value" in main_screen.ids:
                main_screen.ids.name_value.text = str(user["name"])
            if "gender_value" in main_screen.ids:
                main_screen.ids.gender_value.text = user["gender"].capitalize()
        else:
            self.show_info = False

        


        # ✅ Restore last skill progress label
        if self.store.exists("progress"):
            progress_data = self.store.get("progress")
            if "last_skill" in progress_data:
                last_skill = progress_data["last_skill"]
                display_name = self.get_skill_name(last_skill)
                main_screen = self.root.get_screen("main")
                main_screen.ids.last_skill_label.text = f"You stopped at {display_name}"

        # ✅ Initialize all skill progress at 0% if not already set
        if not self.store.exists("skill_progress"):
            default_progress = {
                "leadership": 0,
                "communication": 0,
                "critical_thinking": 0,
                "creativity": 0
            }
            self.store.put("skill_progress", **default_progress)
            print("🆕 Initialized all skills progress to 0%")







        
        

    def next_screen(self, dt):
        if self.show_info:
            self.root.current = "main"
        else:
            self.root.current = "info"

    def check_and_continue(self):
        """Validate all fields before continuing."""
        info_screen = self.root.get_screen("informations")
        name_field = info_screen.ids.name_field
        age_field = info_screen.ids.age_field
        male_btn = info_screen.ids.male_btn
        female_btn = info_screen.ids.female_btn

        name_text = name_field.text.strip()
        age_text = age_field.text.strip()

        # Reset colors to normal
        normal_color = (0.95, 0.95, 0.95, 1)
        name_field.fill_color_normal = normal_color
        age_field.fill_color_normal = normal_color
        male_btn.md_bg_color = self.male_color
        female_btn.md_bg_color = self.female_color

        has_error = False

        # --- Validate name ---
        if not name_text:
            name_field.fill_color_normal = (1, 0.4, 0.4, 1)  # red
            has_error = True

        # --- Validate age ---
        if not age_text.isdigit():
            age_field.fill_color_normal = (1, 0.4, 0.4, 1)
            has_error = True
        else:
            age = int(age_text)
            if age <= 0 or age > 120:
                age_field.fill_color_normal = (1, 0.4, 0.4, 1)
                has_error = True

        # --- Validate gender ---
        if not self.selected_gender:
            male_btn.md_bg_color = (1, 0.4, 0.4, 1)
            female_btn.md_bg_color = (1, 0.4, 0.4, 1)
            has_error = True

        # ✅ All valid -> move to main screen
        if not has_error:
            
            self.store.put("user", 
               name=name_field.text.strip(), 
               age=int(age_field.text.strip()), 
               gender=self.selected_gender)
            print("✅ Data saved!")

                    # ✅ Immediately update the profile page labels
            main_screen = self.root.get_screen("main")
            main_screen.ids.welcome_label.text = f"Welcome {name_field.text.strip()}!"
            
            # If the labels exist in your KV file:
            if "age_value" in main_screen.ids:
                main_screen.ids.age_value.text = age_field.text.strip()

            if "name_value" in main_screen.ids:
                main_screen.ids.name_value.text = name_field.text.strip()
            if "gender_value" in main_screen.ids:
                main_screen.ids.gender_value.text = self.selected_gender.capitalize()
        
            self.root.current = "main"

    def save_account_changes(self):
        """Validate and save edited name and age."""
        edit_screen = self.root.get_screen("accedit")
        name_field = edit_screen.ids.edit_name_field
        age_field = edit_screen.ids.edit_age_field

        name_text = name_field.text.strip()
        age_text = age_field.text.strip()

        # Reset colors
        normal_color = (0.95, 0.95, 0.95, 1)
        name_field.fill_color_normal = normal_color
        age_field.fill_color_normal = normal_color

        has_error = False

        # Validate name
        if not name_text:
            name_field.fill_color_normal = (1, 0.4, 0.4, 1)
            has_error = True

        # Validate age
        if not age_text.isdigit():
            age_field.fill_color_normal = (1, 0.4, 0.4, 1)
            has_error = True
        else:
            age = int(age_text)
            if age < 1 or age > 120:
                age_field.fill_color_normal = (1, 0.4, 0.4, 1)
                has_error = True

        if has_error:
            Snackbar(text="Please enter valid name and age").open()
            return

        # ✅ Save to JSON
        if self.store.exists("user"):
            user_data = self.store.get("user")
            gender = user_data.get("gender", "N/A")
            self.store.put("user", name=name_text, age=int(age_text), gender=gender)
        else:
            self.store.put("user", name=name_text, age=int(age_text), gender="N/A")

        # ✅ Update profile labels
        main_screen = self.root.get_screen("main")
        main_screen.ids.name_value.text = name_text
        main_screen.ids.age_value.text = age_text

        Snackbar(text="Account updated successfully!").open()
        self.root.current = "main"


        
            
            
        


if __name__ == "__main__":
    MyApp().run()
