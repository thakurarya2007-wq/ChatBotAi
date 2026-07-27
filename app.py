
import customtkinter as ctk
import threading
import requests

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "llama3.2"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Smart AI Assistant")
        self.geometry("1100x700")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.grid(row=0, column=0, rowspan=2, sticky="ns")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(self.sidebar, text="🤖 Smart AI", font=("Arial",22,"bold")).pack(pady=20)
        ctk.CTkButton(self.sidebar,text="New Chat",command=self.clear_chat).pack(fill="x",padx=15,pady=5)
        ctk.CTkButton(self.sidebar,text="About",command=self.about).pack(fill="x",padx=15,pady=5)

        self.header=ctk.CTkFrame(self,height=50)
        self.header.grid(row=0,column=1,sticky="ew")
        ctk.CTkLabel(self.header,text="Offline AI Assistant (Ollama)",font=("Arial",18,"bold")).pack(side="left",padx=20,pady=10)

        self.chat=ctk.CTkTextbox(self,font=("Consolas",14),wrap="word")
        self.chat.grid(row=1,column=1,sticky="nsew",padx=10,pady=(0,10))
        self.chat.insert("end","🤖 Hello! I'm your AI assistant.\n\n")

        bottom=ctk.CTkFrame(self)
        bottom.grid(row=2,column=1,sticky="ew",padx=10,pady=10)
        bottom.grid_columnconfigure(0,weight=1)

        self.entry=ctk.CTkEntry(bottom,placeholder_text="Type your message...")
        self.entry.grid(row=0,column=0,sticky="ew",padx=(0,10))
        self.entry.bind("<Return>",lambda e:self.send())

        ctk.CTkButton(bottom,text="Send",width=100,command=self.send).grid(row=0,column=1)

    def about(self):
        self.chat.insert("end","\nℹ️ Smart AI Assistant using Python + Ollama\n")

    def clear_chat(self):
        self.chat.delete("1.0","end")

    def send(self):
        msg=self.entry.get().strip()
        if not msg:
            return
        self.entry.delete(0,"end")
        self.chat.insert("end",f"\n👤 {msg}\n")
        self.chat.insert("end","🤖 Thinking...\n")
        self.chat.see("end")
        threading.Thread(target=self.ask,args=(msg,),daemon=True).start()

    def ask(self,prompt):
        try:
            r=requests.post(
                OLLAMA_URL,
                json={"model":MODEL,"prompt":prompt,"stream":False},
                timeout=120
            )
            data=r.json()
            reply=data.get("response","No response received.")
        except Exception as e:
            reply=f"Error: {e}"

        self.after(0,lambda:self.display(reply))

    def display(self,text):
        content=self.chat.get("1.0","end")
        idx=content.rfind("🤖 Thinking...")
        if idx!=-1:
            self.chat.delete(f"1.0+{idx}c","end")
        self.chat.insert("end",f"🤖 {text}\n\n")
        self.chat.see("end")

if __name__=="__main__":
    App().mainloop()
