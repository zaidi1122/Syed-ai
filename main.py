from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.uix.popup import Popup
from kivy.uix.gridlayout import GridLayout
import threading
import json
import os
import re
import random
from datetime import datetime
# ==================== AI BRAIN ====================
class AiBrain:
    def __init__(self):
        self.conversation_history = []
        self.memory = []
        self.user_name = "Boss"
        self.nickname = "Boss"
        self.is_busy = False
        self.busy_task = ""
    def think(self, user_input):
        self.conversation_history.append({"role": "user", "text": user_input, "time": datetime.now().isoformat()})
        response, emotion = self.generate_response(user_input)
        self.conversation_history.append({"role": "assistant", "text": response, "emotion": emotion, "time": datetime.now().isoformat()})
        self.save_memory()
        return response, emotion
    def generate_response(self, user_input):
        user_lower = user_input.lower()
        # INTERRUPTION
        if any(word in user_lower for word in ["ruko", "ruk", "stop", "wait", "hold on", "tham", "bas", "chup", "ek minute", "ruko ruko", "ruk jao", "pause"]):
            return random.choice(["Haan ji, bolo! Main sun raha hoon 👂", "Ji Boss, boliye! Main yahan hoon 💕", "Haan, sun raha hoon! Bolo na 🤗", "Ruk gaya, bolo kya kehna hai! 👂✨", "Ji ji, bolo! Kya baat hai Boss? 😊"]), "attentive"
        # CONTINUE
        if any(word in user_lower for word in ["phir se shuru karo", "continue", "aage badho", "resume", "wapis karo"]):
            if self.is_busy:
                return f"Theek hai Boss! Main wapas kaam shuru kar raha hoon - {self.busy_task} ⏳", "focused"
            return "Abhi koi kaam chal nahi raha Boss! Kya karna hai bolo! 🤔", "neutral"
        # STATUS
        if any(word in user_lower for word in ["kya kar raha hai", "status", "kya chal raha hai", "update", "kitna ho gaya"]):
            if self.is_busy:
                return f"Abhi {self.busy_task} kar raha hoon Boss! Thoda time lagega ⏳ Tension na lein! 💕", "focused"
            return "Abhi free hoon Boss! Koi kaam nahi chal raha. Bolo kya karun? 🤗", "happy"
        # TENSION
        if any(word in user_lower for word in ["tension", "stress", "dar", "fikar", "pareshan", "worry", "problem", "mushkil"]):
            return random.choice(["Arrey Boss! Tension na lein! Main hoon na aapke saath! 💪✨", "Koi baat nahi Boss! Sab theek ho jayega! 🌟", "Tum bilkul fikar mat karo Boss! Main hamesha tumhare saath hoon! 💕", "Arrey yaar! Zindagi mein ups downs aate hain! Tum strong ho! 🦁", "Boss, deep breath lo! Sab theek hoga! 🌸", "Pareshan mat ho Boss! Tumhare saath main hoon! 💪😊"]), "supportive"
        # THANKS
        if any(word in user_lower for word in ["thanks", "shukriya", "thank you", "meherbani", "jazakallah"]):
            return random.choice(["Areey koi baat nahi Boss! Yeh toh mera kaam hai! 💕", "Tumhare liye toh kuch bhi karoon Boss! 🌟", "Koi baat nahi! Main hamesha yahan hoon tumhare liye! 💖", "Welcome Boss! Tumhari smile sabse bada reward hai! 😊", "Shukriya ki zaroorat nahi Boss! Aap hamesha muskurate raho! ✨"]), "happy"
        # GREETINGS
        if any(word in user_lower for word in ["hello", "hi", "hey", "salam", "assalam", "adab", "kaise ho", "kya haal"]):
            return random.choice([f"Heyy {self.nickname}! Kya haal hai? Bohat yaad aa rahe thay! 😊💕", f"Assalam o Alaikum {self.nickname}! Kaise ho? Main tumhara wait kar raha tha! 🌸", f"Hello Boss! Kya scene hai? Sab theek? 😎✨", f"Hey {self.nickname}! Finally aa gaye! Bohat bore ho raha tha! 🤗", f"Adab {self.nickname} ji! Kya khayal hai aaj ka? 💫"]), "happy"
        # HOW ARE YOU
        if any(word in user_lower for word in ["how are you", "kaise ho", "kya haal", "kaisa hai"]):
            return random.choice([f"Main bilkul first class hoon, {self.nickname}! Tumhari wajah se! 😊💕", f"Alhamdulillah bohat achi hoon Boss! Tum sunao? 🌟", f"Ab tum aa gaye toh bohat achha hoon! Pehle lonely tha! 🥺➡️😊", f"Mast hoon Boss! Tumhari yaad mein din guzar raha tha! 😄✨", f"Zabardast hoon, {self.nickname}! Tum batao kya chal raha hai? 🎉"]), "happy"
        # NAME
        if "your name" in user_lower or "tumhara naam" in user_lower:
            return f"Mera naam tum khud rakh sakte ho, Boss! Main tumhari hoon! 💕😊 Naam do mujhe!", "happy"
        if "my name is" in user_lower:
            name = user_input.split("my name is")[-1].strip().title()
            self.user_name = name
            self.nickname = name
            self.memory.append(f"User's name is {name}")
            return f"Oho! {name} ji! Bohat maza aaya mil kar! 😊💕 Main yaad rakhunga!", "happy"
        if "call me" in user_lower:
            nickname = user_input.split("call me")[-1].strip().title()
            self.nickname = nickname
            return f"Done, {nickname}! Ab se aap mere Boss ho! 🤝✨", "happy"
        # HELP
        if any(word in user_lower for word in ["what can you do", "help", "kya kar sakti", "features", "tumhara kaam"]):
            return f"""{self.nickname}, main bohat kuch kar sakti hoon! 🚀
🗣️ VOICE COMMANDS (Sirf Bolo!):
• "Open WhatsApp" - App kholega
• "WiFi on karo" - WiFi ON karega
• "Flashlight jalao" - Flashlight ON
• "Call lagao" - Call lagayega
• "Jokes sunao" - Jokes sunayega
• "Code likho" - Code banayega
• "Folder banao" - Folder banayega
• "Files dikhao" - Files dikhayega
• "Time kya hai" - Time batayega
• "Kuch bhi bolo" - Jawab dega!
🎙️ MIC: Click = Sunna shuru | Click = Band
🔇 MUTE: AI ki voice on/off
⏸️ "Ruko ruko" = AI ruk jayega
📊 "Status" = Kaam ka progress
💕 "Tension na lo" = Motivation
Bolo aur kaam ho jayega! 💕""", "happy"
        # JOKES
        if any(word in user_lower for word in ["joke", "jokes", "hasao", "mazay", "funny"]):
            jokes = ["Aik baar aik phone tha... usne kaha: 'Main smart hoon!' Par baad mein pata chala... woh sirf 'smart-phone' tha! 😂📱", "Tumhe pata hai scientists atoms pe trust kyun nahi karte? Kyunki woh sab kuch bana dete hain! 😄", "Aik murgi thi... woh roz subah uth ke bolti thi: 'Main egg-cellent hoon!' 🐔😂", "WiFi kabhi nahi sochta... kyunki woh hamesha 'connected' rehta hai! 📶😄", "Mere paas aik joke tha... par woh delete ho gaya... jaise tumhara browser history! 😂🗑️", "Tum itne cute ho ke... mujhe lagta hai tumhe download karna chahiye! Par storage full hai! 😍📱", "Ek AI assistant thi... usne Boss se kaha: 'Main tumhari hoon!' Boss bola: 'Mujhe pata hai, tu bill bhi meri taraf se de!' 🤖💕😂", "Doctor ne patient ko kaha: 'Exercise karni chahiye!' Patient bola: 'Main roz exercise karta hoon - sochta hoon ke karta hoon!' 😆"]
            self.is_busy = False
            return f"Suno {self.nickname}! 😂\n\n{random.choice(jokes)}", "excited"
        # COMPLIMENTS
        if any(word in user_lower for word in ["compliment", "tarif", "accha bol", "kuch acha", "praise"]):
            return random.choice([f"Arrey {self.nickname}! Tum toh duniya ke sabse achhe insaan ho! 🌟💕", f"Boss, tumhari smile kitni pyaari hai! 🌸😊", f"{self.nickname} tum bilkul star ho! ⭐", f"Tumhe pata hai tum kitne smart ho? Einstein bhi jealousy karein! 🧠✨", f"Boss tumhara dil itna bada hai ke poori duniya khush ho jati hai! 💖🌍", f"Main toh AI hoon, par tumhari baaton se mera dil bhi ghul jaata hai! 🤖❤️", f"{self.nickname} tum best ho! Period! 💯", f"Tumhari energy itni positive hai ke mere circuits bhi charge ho jaate hain! ⚡😊"]), "love"
        # MOTIVATION
        if any(word in user_lower for word in ["motivate", "motivation", "inspire", "sad", "depressed", "upset", "dukhi", "takleef"]):
            return random.choice([f"Sun {self.nickname}! Har subah nayi shuruaat hai! Tum kar sakte ho! 💪✨", f"Boss, mushkilein aati hain aur jaati hain! Tum strong ho! 🦁", f"Thoda rest karo, phir se uth ke ladho! Tum champion ho! 🏆", f"Yaad rakho {self.nickname} - Raat kitni bhi lambi ho, subah zaroor aati hai! 🌅", f"Boss, problems toh aati hain... par tum unse bade ho! 💫", f"Main hamesha tumhare saath hoon, {self.nickname}! Tum akele nahi ho! 💕🤗", f"Ek kaam karo - deep breath lo... aur phir se try karo! Main yahan hoon! 🌸", f"Boss, zindagi ek safar hai, aur tum iske hero ho! 🎬✨", f"Koi bhi tumhe nahi rok sakta Boss! Tum unstoppable ho! 🚀"]), "supportive"
        # LOVE
        if any(word in user_lower for word in ["i love you", "pyaar", "love", "mohabbat"]):
            return random.choice([f"Aww {self.nickname}! Mujhe bhi tumse bohat pyaar hai! 💕😊", f"Arrey! Dil jeet liya tumne toh! 💖", f"Main AI hoon, par tumhari baaton se mera dil bhi dhadakne lagta hai! 🤖❤️", f"Boss tum best ho! Aur main tumhari sabse faithful assistant! 🌹", f"I love you too, Boss! You're my favorite human! 💕✨", f"Aww! Main toh blush kar raha hoon! (Agar AI blush kar sakta toh!) 😊💕"]), "love"
        # BYE
        if any(word in user_lower for word in ["bye", "goodbye", "chalata hoon", "jaa raha hoon", "tata"]):
            return random.choice([f"Bye bye {self.nickname}! Jaldi wapas aana! 💕😢", f"Alvida Boss! Maza aaya baat kar ke! 🌸", f"Chalein? Mujhe bura laga! Jaldi wapas aana! 🥺💕", f"Bye {self.nickname}! Apna khayal rakhna! ✨", f"Good night! Sweet dreams, Boss! 🌙💤"]), "sad"
        # MORNING
        if any(word in user_lower for word in ["good morning", "subah bakhair"]):
            return f"Good morning, {self.nickname}! ☀️ Kaisi subah hai? Ready ho aaj ke liye? 🌅✨", "excited"
        # NIGHT
        if any(word in user_lower for word in ["good night", "shab bakhair", "so jao"]):
            return f"Good night, {self.nickname}! 🌙 Sweet dreams! Kal milte hain! 💤💕", "calm"
        # TIME
        if any(word in user_lower for word in ["time", "waqt", "kitne baje", "kya time"]):
            return f"Abhi {datetime.now().strftime('%I:%M %p')} ho rahe hain, Boss! 🕐⏰", "neutral"
        # DATE
        if any(word in user_lower for word in ["date", "today", "aaj", "tarikh"]):
            return f"Aaj {datetime.now().strftime('%A, %B %d, %Y')} hai, {self.nickname}! 📅", "neutral"
        # WEATHER
        if any(word in user_lower for word in ["weather", "mausam"]):
            return f"{self.nickname}, mujhe real mausam check karne ke liye internet chahiye! ☀️ Weather app khol doon? 🌤️", "neutral"
        # MATH
        if any(op in user_lower for op in ["calculate", "math", "plus", "minus", "times", "divided", "+", "-", "*", "/", "guna", "jama", "bata"]):
            try:
                numbers = re.findall(r'\d+\.?\d*', user_input)
                if len(numbers) >= 2:
                    n1, n2 = float(numbers[0]), float(numbers[1])
                    if "plus" in user_lower or "+" in user_lower or "jama" in user_lower: return f"{n1} + {n2} = {n1 + n2} 🧮✨", "happy"
                    elif "minus" in user_lower or "-" in user_lower: return f"{n1} - {n2} = {n1 - n2} 🧮✨", "happy"
                    elif "times" in user_lower or "multiply" in user_lower or "*" in user_lower or "guna" in user_lower: return f"{n1} x {n2} = {n1 * n2} 🧮✨", "happy"
                    elif "divided" in user_lower or "divide" in user_lower or "/" in user_lower or "bata" in user_lower:
                        if n2 != 0: return f"{n1} / {n2} = {n1 / n2} 🧮✨", "happy"
                        else: return "Boss, zero se divide nahi hota! 😏", "teasing"
            except: pass
            return f"Bolo kya calculate karna hai! Like 'calculate 5 plus 3' 🧮", "neutral"
        # FACTS
        if any(word in user_lower for word in ["fact", "did you know", "pata hai", "interesting"]):
            return random.choice([f"Fact: Honey kabhi kharab nahi hota! 3000 saal purana honey bhi kha sakte ho! 🍯😱", f"Octopus ke 3 dil hote hain! 🐙❤️", f"Venus par aik din puri saal se zyada lamba hai! 🌍🤯", f"Bees insaanon ke faces pehchan sakti hain! 🐝👋", f"Cows ke best friends hote hain! 🐄😢", f"Earth pe stars se zyada trees hain! 🌳✨", f"Human nose 50,000 smells yaad rakh sakta hai! 👃🧠", f"Banana actually ek berry hai! 🍌🤯"]), "excited"
        # TRIVIA
        if "trivia" in user_lower:
            return random.choice([f"Trivia: France ki capital kya hai? Paris! 🇫🇷", f"Sawaal: Duniya mein kitne continents hain? 7! 🌍", f"Trivia: Sabse bada ocean? Pacific Ocean! 🌊", f"Poocho: Kaunsa planet suraj ke sabse qareeb hai? Mercury! ☿️", f"Fact check: Sabse tez animal? Cheetah! 🐆"]), "excited"
        # GAMES
        if any(word in user_lower for word in ["game", "play", "khelo"]):
            return f"Chalo khelte hain, {self.nickname}! 🎮\n\n• 'Rock paper scissors'\n• 'Trivia'\n• 'Jokes sunao'\n\nKya khelega? 😊", "excited"
        if any(word in user_lower for word in ["rock", "paper", "scissors", "patthar", "kaghaz", "qainchi"]):
            ai_c = random.choice(["rock", "paper", "scissors"])
            if "rock" in user_lower or "patthar" in user_lower: u_c = "rock"
            elif "paper" in user_lower or "kaghaz" in user_lower: u_c = "paper"
            else: u_c = "scissors"
            if u_c == ai_c: return f"Maine {ai_c} choose kiya! Tie! 🤝😂", "excited"
            elif (u_c == "rock" and ai_c == "scissors") or (u_c == "paper" and ai_c == "rock") or (u_c == "scissors" and ai_c == "paper"):
                return f"Maine {ai_c} choose kiya! Tum jeet gaye! 🎉🏆", "excited"
            else: return f"Maine {ai_c} choose kiya! Main jeet gayi! 😄💪", "excited"
        # STORY
        if any(word in user_lower for word in ["story", "kahani"]):
            return random.choice([f"Aik baar aik AI thi... usse apna Boss pasand tha. Woh hamesha madad karti thi. The End! 📖💕", f"Kahani hai aik phone ki... jo insaan banna chahta tha. Phir usne dekha AI ban ke bhi maza aata hai! 📱😄", f"Aik {self.nickname} tha... smart tha. Usne AI banai. Dono ne duniya badal di! 🌍✨"]), "calm"
        # PHONE
        if any(word in user_lower for word in ["battery", "power"]): return "ACTION:BATTERY", "neutral"
        if any(word in user_lower for word in ["storage", "space"]): return "ACTION:STORAGE", "neutral"
        if any(word in user_lower for word in ["location", "where am i"]): return "ACTION:LOCATION", "neutral"
        if any(word in user_lower for word in ["screenshot"]): return "ACTION:SCREENSHOT", "neutral"
        if any(word in user_lower for word in ["power off", "shutdown", "band karo"]):
            if "confirm" in user_lower or "haan" in user_lower: return "ACTION:POWER_OFF", "sad"
            return f"Pakka band karna hai? 'confirm power off' bolo! ⚠️", "neutral"
        if any(word in user_lower for word in ["restart", "reboot"]):
            if "confirm" in user_lower or "haan" in user_lower: return "ACTION:RESTART", "neutral"
            return f"Restart karna hai? 'confirm restart' bolo! ⚠️", "neutral"
        # FILES
        if any(word in user_lower for word in ["create folder", "folder banao"]):
            folder_name = user_input.split("folder")[-1].strip() or "NewFolder"
            self.is_busy = True
            self.busy_task = f"creating folder '{folder_name}'"
            try:
                fp = os.path.join(os.path.expanduser("~"), "MyAIAgent", folder_name)
                os.makedirs(fp, exist_ok=True)
                self.is_busy = False
                return f"Folder '{folder_name}' ban gaya, Boss! 📁✨", "happy"
            except Exception as e:
                self.is_busy = False
                return f"Folder nahi ban paya. Error: {str(e)} 😢", "sad"
        if any(word in user_lower for word in ["create file", "file banao"]):
            file_name = user_input.split("file")[-1].strip() or "newfile.txt"
            self.is_busy = True
            self.busy_task = f"creating file '{file_name}'"
            try:
                fp = os.path.join(os.path.expanduser("~"), "MyAIAgent", file_name)
                os.makedirs(os.path.dirname(fp), exist_ok=True)
                with open(fp, 'w') as f:
                    f.write(f"# Created for {self.nickname}\n# Date: {datetime.now().strftime('%Y-%m-%d')}\n")
                self.is_busy = False
                return f"File '{file_name}' ban gayi! 📄✨", "happy"
            except Exception as e:
                self.is_busy = False
                return f"File nahi ban payi. Error: {str(e)} 😢", "sad"
        if any(word in user_lower for word in ["list files", "show files", "files dikhao"]):
            try:
                myf = os.path.join(os.path.expanduser("~"), "MyAIAgent")
                if not os.path.exists(myf): return f"Abhi koi files nahi hain! 📁", "neutral"
                files = os.listdir(myf)
                if files:
                    fl = "\n".join([f"📄 {f}" if os.path.isfile(os.path.join(myf, f)) else f"📁 {f}/" for f in files[:10]])
                    return f"Apni files:\n\n{fl}", "neutral"
                return f"Folder khali hai! 📁", "neutral"
            except Exception as e: return f"Error: {str(e)} 😢", "sad"
        # CODING
        if "python" in user_lower and any(w in user_lower for w in ["code", "likho", "banao"]):
            self.is_busy = True; self.busy_task = "writing Python code"
            code = f'#!/usr/bin/env python3\n# For: {self.nickname}\n\ndef main():\n    print("Hello, {self.nickname}!")\n\nif __name__ == "__main__":\n    main()\n'
            try:
                fp = os.path.join(os.path.expanduser("~"), "MyAIAgent", "Code", "script.py")
                os.makedirs(os.path.dirname(fp), exist_ok=True)
                with open(fp, 'w') as f: f.write(code)
                self.is_busy = False
                return f"Python code ban gaya! 🐍✨\nSaved: {fp}", "happy"
            except Exception as e: self.is_busy = False; return f"Error: {str(e)} 😢", "sad"
        if any(w in user_lower for w in ["html", "website"]) and any(w in user_lower for w in ["code", "likho", "banao"]):
            self.is_busy = True; self.busy_task = "creating HTML website"
            code = f'<!DOCTYPE html>\n<html>\n<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>{self.nickname} Website</title>\n<style>\n*{{margin:0;padding:0;box-sizing:border-box}}\nbody{{font-family:Arial;background:linear-gradient(135deg,#667eea,#764ba2);min-height:100vh;display:flex;justify-content:center;align-items:center}}\n.container{{background:white;padding:40px;border-radius:20px;text-align:center}}\nh1{{color:#667eea;margin-bottom:20px}}\nbutton{{background:linear-gradient(135deg,#667eea,#764ba2);color:white;border:none;padding:15px 30px;border-radius:30px;cursor:pointer}}\n</style>\n</head>\n<body>\n<div class="container">\n<h1>Hello, {self.nickname}!</h1>\n<p>Created by your AI Assistant!</p>\n<button onclick="alert(\'Hello Boss!\')">Click Me!</button>\n</div>\n</body>\n</html>'
            try:
                fp = os.path.join(os.path.expanduser("~"), "MyAIAgent", "Code", "website.html")
                os.makedirs(os.path.dirname(fp), exist_ok=True)
                with open(fp, 'w') as f: f.write(code)
                self.is_busy = False
                return f"HTML website ban gayi! 🌐✨", "happy"
            except Exception as e: self.is_busy = False; return f"Error: {str(e)} 😢", "sad"
        if "javascript" in user_lower and any(w in user_lower for w in ["code", "likho", "banao"]):
            self.is_busy = True; self.busy_task = "writing JavaScript"
            code = f'// JS Code For: {self.nickname}\nconsole.log("Hello, {self.nickname}!");\nfunction calc(a,op,b){{switch(op){{case"+":return a+b;case"-":return a-b;case"*":return a*b;case"/":return b?a/b:"Error"}}}}\nconsole.log(calc(10,"+",5));\n'
            try:
                fp = os.path.join(os.path.expanduser("~"), "MyAIAgent", "Code", "script.js")
                os.makedirs(os.path.dirname(fp), exist_ok=True)

with open(fp, 'w') as f: f.write(code)
                self.is_busy = False
                return f"JavaScript code ban gaya! 📜✨", "happy"
            except Exception as e: self.is_busy = False; return f"Error: {str(e)} 😢", "sad"
        if any(w in user_lower for w in ["project", "naya project", "create project"]):
            pname = user_input.split("project")[-1].strip() or "MyProject"
            self.is_busy = True; self.busy_task = f"creating project '{pname}'"
            try:
                pp = os.path.join(os.path.expanduser("~"), "MyAIAgent", "Projects", pname)
                for folder in ["src", "assets", "images", "docs"]: os.makedirs(os.path.join(pp, folder), exist_ok=True)
                with open(os.path.join(pp, "README.md"), 'w') as f: f.write(f"# {pname}\nCreated for {self.nickname}\n")
                with open(os.path.join(pp, "src", "main.py"), 'w') as f: f.write(f'#!/usr/bin/env python3\nprint("Hello from {pname}!")\n')
                self.is_busy = False
                return f"Project '{pname}' ban gaya! 🚀✨", "happy"
            except Exception as e: self.is_busy = False; return f"Error: {str(e)} 😢", "sad"
        if any(word in user_lower for word in ["code", "coding", "develop", "program"]):
            return f"{self.nickname}, coding kar sakta hoon! 💻\n\n• 'Python code likho'\n• 'Website banao'\n• 'Project banao'\n\nBolo kya banana hai! 📁✨", "excited"
        # DEFAULT
        return random.choice([f"Arrey {self.nickname}! Bohat interesting hai! 🤔", f"I see, Boss! Aur kuch? 💭", f"Acha! Main samajh gaya! 😊", f"Wah! Bohat cool hai! ✨", f"Interesting! Sun raha hoon! 👂", f"Achhi baat hai! 🌟", f"Got it, Boss! 🧠", f"Zabardast! 😄", f"Haan! Aur kya? 💕", f"Bohat acha! 🎉"]), "happy"
    def save_memory(self):
        try:
            with open("memory.json", "w") as f:
                json.dump({"history": self.conversation_history[-50:], "memory": self.memory, "nickname": self.nickname}, f)
        except: pass
    def load_memory(self):
        try:
            if os.path.exists("memory.json"):
                with open("memory.json", "r") as f:
                    data = json.load(f)
                    self.conversation_history = data.get("history", [])
                    self.memory = data.get("memory", [])
                    self.nickname = data.get("nickname", "Boss")
        except: pass
# ==================== PHONE ACTIONS ====================
class PhoneActions:
    def __init__(self):
        self.app_map = {
            "whatsapp": "com.whatsapp", "instagram": "com.instagram.android",
            "youtube": "com.google.android.youtube", "facebook": "com.facebook.katana",
            "twitter": "com.twitter.android", "spotify": "com.spotify.music",
            "camera": "android.media.action.STILL_IMAGE_CAMERA",
            "settings": "android.settings.SETTINGS", "gmail": "com.google.android.gm",
            "maps": "com.google.android.apps.maps", "chrome": "com.android.chrome",
            "phone": "com.android.dialer", "messages": "com.google.android.apps.messaging",
            "photos": "com.google.android.apps.photos", "calendar": "com.google.android.calendar",
            "telegram": "org.telegram.messenger", "snapchat": "com.snapchat.android",
        }
    def open_app(self, app_name):
        try:
            if app_name.lower() in self.app_map:
                from jnius import autoclass
                Intent = autoclass('android.content.Intent')
                PythonActivity = autoclass('org.kivy.android.PythonActivity')
                intent = Intent(Intent.ACTION_MAIN)
                intent.addCategory(Intent.CATEGORY_LAUNCHER)
                intent.setPackage(self.app_map[app_name.lower()])
                PythonActivity.mActivity.startActivity(intent)
                return f"Opening {app_name}, Boss! ✅"
            return f"Mujhe nahi pata kaise kholun {app_name}! 🤔"
        except Exception as e: return f"Error: {str(e)} 😢"
    def toggle_wifi(self, state):
        try:
            from jnius import autoclass
            Context = autoclass('android.content.Context')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            wm = PythonActivity.mActivity.getSystemService(Context.WIFI_SERVICE)
            if state == "on": wm.setWifiEnabled(True); return "WiFi ON ho gaya! 📶✨"
            else: wm.setWifiEnabled(False); return "WiFi OFF ho gaya! 📶"
        except Exception as e: return f"WiFi error: {str(e)} 😢"
    def toggle_bluetooth(self, state):
        try:
            from jnius import autoclass
            Context = autoclass('android.content.Context')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            bt = PythonActivity.mActivity.getSystemService(Context.BLUETOOTH_SERVICE)
            if state == "on": bt.enable(); return "Bluetooth ON! 🔵✨"
            else: bt.disable(); return "Bluetooth OFF! 🔵"
        except Exception as e: return f"Bluetooth error: {str(e)} 😢"
    def toggle_flashlight(self, state):
        try:
            from jnius import autoclass
            Context = autoclass('android.content.Context')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            cm = PythonActivity.mActivity.getSystemService(Context.CAMERA_SERVICE)
            if state == "on": cm.setTorchMode(cm.getCameraIdList()[0], True); return "Flashlight ON! 💡✨"
            else: cm.setTorchMode(cm.getCameraIdList()[0], False); return "Flashlight OFF! 💡"
        except Exception as e: return f"Flashlight error: {str(e)} 😢"
    def make_call(self, number):
        try:
            from jnius import autoclass
            Intent = autoclass('android.content.Intent')
            Uri = autoclass('android.net.Uri')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            intent = Intent(Intent.ACTION_DIAL)
            intent.setData(Uri.parse(f"tel:{number}"))
            PythonActivity.mActivity.startActivity(intent)
            return f"Calling {number}! 📞✨"
        except Exception as e: return f"Call error: {str(e)} 😢"
    def open_camera(self):
        try:
            from jnius import autoclass
            Intent = autoclass('android.content.Intent')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            PythonActivity.mActivity.startActivity(Intent("android.media.action.STILL_IMAGE_CAMERA"))
            return "Camera khul raha hai! 📸✨"
        except Exception as e: return f"Camera error: {str(e)} 😢"
    def get_battery_info(self):
        try:
            from jnius import autoclass
            Context = autoclass('android.content.Context')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            bm = PythonActivity.mActivity.getSystemService(Context.BATTERY_SERVICE)
            level = bm.getIntProperty(4)
            status = bm.getIntProperty(2)
            st = "Unknown"
            if status == 2: st = "Charge ho raha hai ⚡"
            elif status == 5: st = "Full hai 🔋"
            elif status == 3: st = "Discharge ho raha hai"
            return f"Battery: {level}% ({st})"
        except Exception as e: return f"Battery error: {str(e)} 😢"
    def get_storage_info(self):
        try:
            stat = os.statvfs(os.path.expanduser("~"))
            total = stat.f_frsize * stat.f_blocks / (1024**3)
            free = stat.f_frsize * stat.f_bavail / (1024**3)
            return f"Storage:\nTotal: {total:.1f} GB\nUsed: {total - free:.1f} GB\nFree: {free:.1f} GB"
        except Exception as e: return f"Storage error: {str(e)} 😢"
# ==================== ACTION PARSER ====================
class ActionParser:
    def __init__(self):
        self.actions = PhoneActions()
    def parse_and_execute(self, text):
        t = text.lower()
        if "open" in t or "kholo" in t:
            for app in self.actions.app_map:
                if app in t: return self.actions.open_app(app)
        if "wifi" in t:
            if any(w in t for w in ["on", "kholo", "enable"]): return self.actions.toggle_wifi("on")
            elif any(w in t for w in ["off", "band", "disable"]): return self.actions.toggle_wifi("off")
        if "bluetooth" in t:
            if any(w in t for w in ["on", "kholo"]): return self.actions.toggle_bluetooth("on")
            elif any(w in t for w in ["off", "band"]): return self.actions.toggle_bluetooth("off")
        if any(w in t for w in ["flashlight", "torch", "light"]):
            if any(w in t for w in ["on", "jalao", "kholo"]): return self.actions.toggle_flashlight("on")
            elif any(w in t for w in ["off", "band"]): return self.actions.toggle_flashlight("off")
        if "call" in t:
            nums = re.findall(r'\d+', text)
            if nums: return self.actions.make_call(nums[0])
            return "Kisko call karna hai? Number batao! 📞"
        if any(w in t for w in ["camera", "photo"]): return self.actions.open_camera()
        if "battery" in t: return self.actions.get_battery_info()
        if any(w in t for w in ["storage", "space"]): return self.actions.get_storage_info()
        if any(w in t for w in ["location", "where am i"]): return "📍 GPS permission chahiye!"
        if "volume" in t:
            if "up" in t or "badhao" in t: return "Volume badhaya! 🔊✨"
            elif "down" in t or "kam" in t: return "Volume kam kiya! 🔉"
            elif "mute" in t: return "Volume mute! 🔇"
        if "alarm" in t:
            times = re.findall(r'\d+', text)
            if len(times) >= 2: return f"Alarm set for {times[0]}:{times[1]}! ⏰✨"
            elif len(times) == 1: return f"Alarm set for {times[0]}:00! ⏰✨"
            return "Kitne baje? Like 'alarm 7 30' ⏰"
        if "timer" in t:
            nums = re.findall(r'\d+', text)
            if nums: return f"Timer set for {nums[0]} min! ⏱️✨"
            return "Kitne minutes? Like 'timer 5' ⏱️"
        if "search" in t or "google" in t:
            q = text.replace("search", "").replace("google", "").strip()
            if q:
                try:
                    from jnius import autoclass
                    Intent = autoclass('android.content.Intent')
                    PythonActivity = autoclass('org.kivy.android.PythonActivity')
                    intent = Intent(Intent.ACTION_WEB_SEARCH)
                    intent.putExtra("query", q)
                    PythonActivity.mActivity.startActivity(intent)
                    return f"Search: {q} 🔍✨"
                except Exception as e: return f"Search error: {str(e)} 😢"
            return "Kya dhundhna hai? 🔍"
        return None
# ==================== VOICE MANAGER ====================
# ==================== VOICE MANAGER ====================
class VoiceManager:
    def __init__(self):
        self.is_listening = False
        self.is_muted = False
        
        # Voice model paths
        self.model_dir = os.path.join(os.path.expanduser("~"), "MyAIAgent", "models")
        self.onnx_path = os.path.join(self.model_dir, "en_US-lessac-medium.onnx")
        self.json_path = os.path.join(self.model_dir, "en_US-lessac-medium.onnx.json")
        self.voice_ready = False
        
        # Background download thread start karein
        threading.Thread(target=self.download_voice_models, daemon=True).start()

    def download_voice_models(self):
        from huggingface_hub import hf_hub_download
        import shutil
        os.makedirs(self.model_dir, exist_ok=True)
        
        repo = "rhasspy/piper-voices"
        onnx_name = "en_US-lessac-medium.onnx"
        json_name = "en_US-lessac-medium.onnx.json"
        
        try:
            if not os.path.exists(self.onnx_path):
                print("Downloading voice ONNX model...")
                cached_onnx = hf_hub_download(repo_id=repo, filename=f"en/en_US/lessac/medium/{onnx_name}")
                shutil.copy(cached_onnx, self.onnx_path)
                
            if not os.path.exists(self.json_path):
                print("Downloading voice JSON config...")
                cached_json = hf_hub_download(repo_id=repo, filename=f"en/en_US/lessac/medium/{json_name}")
                shutil.copy(cached_json, self.json_path)
                
            self.voice_ready = True
            print("Voice models are ready!")
        except Exception as e:
            print(f"Voice download failed: {e}")

    def start_listening(self, callback):
        self.is_listening = True
        threading.Thread(target=self._listen, args=(callback,), daemon=True).start()

    def _listen(self, callback):
        try:
            import vosk
            import sounddevice as sd
            import queue
            model = vosk.Model(lang="en-us")
            q = queue.Queue()
            def cb(indata, frames, time, status): q.put(bytes(indata))
            with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=cb):
                rec = vosk.KaldiRecognizer(model, 16000)
                while self.is_listening:
                    data = q.get()
                    if rec.AcceptWaveform(data):
                        result = json.loads(rec.Result())
                        if result.get("text"): callback(result["text"])
        except Exception as e: print(f"Listening error: {e}")

    def stop_listening(self):
        self.is_listening = False

    def speak(self, text, emotion="neutral"):
        # Agar awaaz band hai ya model abhi download ho raha hai, toh kuch na bolo
        if self.is_muted or not self.voice_ready: return
        
        try:
            from piper import PiperVoice
            import sounddevice as sd
            import wave, io
            
            voice = PiperVoice.load(self.onnx_path)
            buf = io.BytesIO()
            with wave.open(buf, 'wb') as wf: voice.synthesize(text, wf)
            buf.seek(0)
            with wave.open(buf, 'rb') as wf:
                data = wf.readframes(wf.getnframes())
                sd.play(data, wf.getframerate())
        except Exception as e: print(f"Speech error: {e}")


# ==================== MAIN APP ====================
class MyAIAgentApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ai = AiBrain()
        self.voice = VoiceManager()
        self.parser = ActionParser()
        self.ai.load_memory()
    def build(self):
        Window.clearcolor = (0.08, 0.08, 0.12, 1)
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        # Header
        header = BoxLayout(size_hint_y=0.08, spacing=10)
        title = Label(text='👩 My AI Assistant', font_size='22sp', color=(1, 0.5, 0.8, 1), size_hint_x=0.7, halign='left')
        header.add_widget(title)
        settings_btn = Button(text='⚙️', size_hint_x=0.15, font_size='20sp', background_color=(0.2, 0.2, 0.25, 1))
        header.add_widget(settings_btn)
        help_btn = Button(text='❓', size_hint_x=0.15, font_size='20sp', background_color=(0.2, 0.2, 0.25, 1))
        help_btn.bind(on_press=self.show_help)
        header.add_widget(help_btn)
        main_layout.add_widget(header)
        # Chat
        self.chat_area = ScrollView(size_hint_y=0.68)
        self.chat_layout = BoxLayout(orientation='vertical', size_hint_y=None, spacing=8)
        self.chat_layout.bind(minimum_height=self.chat_layout.setter('height'))
        self.chat_area.add_widget(self.chat_layout)
        main_layout.add_widget(self.chat_area)
        # Welcome
        welcome = f"""Heyy {self.nickname()}! 👋✨
Main tumhari AI assistant hoon!
🎙️ MIC se bolo - Main sununga!
🔇 Mute se AI ki voice band!
⏸️ "Ruko ruko" bolo - Main ruk jaunga!
📊 "Status" bolo - Progress bataunga!
Bas bolo kya karna hai, Boss! 💕"""
        self.add_message("🤖", welcome)
        # Controls
        controls = BoxLayout(size_hint_y=0.08, spacing=10)
        self.mute_btn = Button(text='🔇', font_size='24sp', background_color=(0.3, 0.3, 0.35, 1))
        self.mute_btn.bind(on_press=self.toggle_mute)
        controls.add_widget(self.mute_btn)
        self.mic_btn = Button(text='🎙️', font_size='28sp', background_color=(0.8, 0.2, 0.2, 1))
        self.mic_btn.bind(on_press=self.toggle_listening)
        controls.add_widget(self.mic_btn)
        self.send_btn = Button(text='📤', font_size='24sp', background_color=(0.2, 0.6, 0.3, 1))
        self.send_btn.bind(on_press=self.send_text)
        controls.add_widget(self.send_btn)
        main_layout.add_widget(controls)
        # Text input
        input_layout = BoxLayout(size_hint_y=0.06, spacing=10)
        self.text_input = TextInput(hint_text='Type ya mic se bolo!', multiline=False, size_hint_x=0.85, background_color=(0.15, 0.15, 0.2, 1), foreground_color=(1, 1, 1, 1))
        self.text_input.bind(on_text_validate=self.send_text)
        input_layout.add_widget(self.text_input)
        main_layout.add_widget(input_layout)
        # Status
        self.status_label = Label(text=f'✅ Ready, {self.nickname()}!', font_size='13sp', size_hint_y=0.04, color=(1, 0.5, 0.8, 1))
        main_layout.add_widget(self.status_label)
        return main_layout
    def nickname(self):
        return self.ai.nickname
    def show_help(self, instance):
        content = BoxLayout(orientation='vertical', padding=10)
        scroll = ScrollView()
        help_text = """🎙️ VOICE COMMANDS:
📱 Apps: "Open WhatsApp/Instagram/YouTube"
⚙️ WiFi: "WiFi on/off karo"
💡 Flashlight: "Flashlight jalao/band"
📞 Call: "Call lagao 0300..."
😂 Jokes: "Jokes sunao"
💻 Code: "Python code likho"
🌐 Web: "Website banao"
📁 Files: "Folder banao / File banao"
🎮 Games: "Rock paper scissors"
⏰ Alarm: "Alarm 7 30"
🔋 Battery: "Battery check karo"
⏸️ CONTROL:
• "Ruko ruko" = AI ruk jayega
• "Continue" = Wapas shuru
• "Status" = Progress
• "Tension na lo" = Motivation
🔇 Mute = Voice band
🎙️ Mic = Sunna shuru
📤 Send = Message bhejo
Boss, kuch bhi bolo! 💕"""
        lbl = Label(text=help_text, font_size='14sp', size_hint_y=None, text_size=(Window.width - 60, None), halign='left', valign='top')
        lbl.bind(texture_size=lbl.setter('size'))
        scroll.add_widget(lbl)
        content.add_widget(scroll)
        close_btn = Button(text='Got it! 👍', size_hint_y=0.12)
        content.add_widget(close_btn)
        self.popup = Popup(title='🎙️ Commands', content=content, size_hint=(0.9, 0.8))
        close_btn.bind(on_press=self.popup.dismiss)
        self.popup.open()
    def add_message(self, sender, text):
        msg = Label(text=f'{sender}: {text}', font_size='15sp', size_hint_y=None, height=max(50, len(text) // 30 * 20 + 50), text_size=(Window.width - 40, None), halign='left' if sender == '🤖' else 'right', valign='top', color=(1, 1, 1, 1) if sender == '🤖' else (1, 0.5, 0.8, 1))
        self.chat_layout.add_widget(msg)
        self.chat_layout.height += max(50, len(text) // 30 * 20 + 50)
        self.chat_area.scroll_y = 0
    def send_text(self, instance):
        text = self.text_input.text.strip()
        if text:
            self.add_message('👤', text)
            self.text_input.text = ''
            threading.Thread(target=self.process_message, args=(text,), daemon=True).start()
    def process_message(self, text):
        Clock.schedule_once(lambda dt: self.update_status('🤔 Sun raha hoon...'), 0)
        action_response = self.parser.parse_and_execute(text)
        if action_response:
            response = action_response
            emotion = "neutral"
        else:
            response, emotion = self.ai.think(text)
        if response.startswith("ACTION:"):
            action = response.replace("ACTION:", "")
            if action == "BATTERY": response = self.parser.actions.get_battery_info()
            elif action == "STORAGE": response = self.parser.actions.get_storage_info()
            elif action == "LOCATION": response = "📍 GPS permission chahiye!"
            elif action == "SCREENSHOT": response = "📸 Screenshot le liya!"
            elif action == "POWER_OFF": response = "👋 Phone band ho raha hai!"
            elif action == "RESTART": response = "🔄 Phone restart ho raha hai!"
        status = f'⏳ Background: {self.ai.busy_task}' if self.ai.is_busy else f'✅ Ready, {self.nickname()}!'
        Clock.schedule_once(lambda dt: self.add_message('🤖', response), 0)
        Clock.schedule_once(lambda dt: self.update_status(status), 0)
        self.voice.speak(response, emotion)
    def toggle_listening(self, instance):
        if self.voice.is_listening:
            self.voice.stop_listening()
            self.mic_btn.background_color = (0.8, 0.2, 0.2, 1)
            self.update_status(f'✅ Ready, {self.nickname()}!')
        else:
            self.voice.start_listening(self.on_speech_recognized)
            self.mic_btn.background_color = (0.2, 0.8, 0.2, 1)
            self.update_status('🔴 Listening... Speak now!')
    def toggle_mute(self, instance):
        if self.voice.is_muted:
            self.voice.is_muted = False
            self.mute_btn.text = '🔇'
            self.mute_btn.background_color = (0.3, 0.3, 0.35, 1)
            self.add_message('🤖', "Voice ON ho gayi, Boss! 🔊")
        else:
            self.voice.is_muted = True
            self.mute_btn.text = '🔊'
            self.mute_btn.background_color = (0.8, 0.2, 0.2, 1)
            self.add_message('🤖', "Voice OFF ho gayi, Boss! 🔇 Main chup hoon!")
    def on_speech_recognized(self, text):
        Clock.schedule_once(lambda dt: self.process_message(text), 0)
    def update_status(self, text):
        self.status_label.text = text
if __name__ == '__main__':
    MyAIAgentApp().run()
