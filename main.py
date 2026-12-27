from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.storage.jsonstore import JsonStore

class OfflineApp(App):
    def build(self):
        # ఆఫ్‌లైన్ డేటా సేవ్ చేయడానికి JsonStore
        self.store = JsonStore('offline_data.json')
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        self.title_label = Label(
            text="Offline Python Android App", 
            font_size='22sp', 
            size_hint=(1, 0.2)
        )
        
        self.input_box = TextInput(
            hint_text="Ikkada edaina note rayandi...", 
            multiline=False, 
            font_size='18sp',
            size_hint=(1, 0.2)
        )
        
        save_btn = Button(
            text="Save Offline", 
            font_size='18sp', 
            background_color=(0.1, 0.6, 0.2, 1),
            size_hint=(1, 0.15)
        )
        save_btn.bind(on_press=self.save_data)
        
        self.display_label = Label(
            text="Saved Data: Em ledu", 
            font_size='18sp',
            size_hint=(1, 0.45)
        )
        
        # యాప్ ఓపెన్ అయిన వెంటనే పాత డేటాను లోడ్ చేస్తుంది
        self.load_data()
        
        layout.add_widget(self.title_label)
        layout.add_widget(self.input_box)
        layout.add_widget(self.display_label)
        layout.add_widget(save_btn)
        
        return layout

    def save_data(self, instance):
        text = self.input_box.text.strip()
        if text:
            self.store.put('user_note', content=text)
            self.display_label.text = f"Saved Offline:\n{text}"
            self.input_box.text = ""

    def load_data(self):
        if self.store.exists('user_note'):
            saved_text = self.store.get('user_note')['content']
            self.display_label.text = f"Saved Offline:\n{saved_text}"

if __name__ == '__main__':
    OfflineApp().run()
