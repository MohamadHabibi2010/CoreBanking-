from tkinter import StringVar
import ttkbootstrap as ttk
import random
import string
from PIL import Image, ImageDraw, ImageFont,ImageTk


class Captcha(ttk.Frame):
    def __init__(self,parent):
        super().__init__(parent)

        self.captcha = ''
        self.columnconfigure(1, weight=1)

        self.var = StringVar()

        self.captcha_label = ttk.Label(self)
        self.captcha_label.grid(row=0,column=0,sticky="we")

        self.captcha_entry = ttk.Entry(self, bootstyle="primary")
        self.captcha_entry.grid(column=1,padx=(10,0), row=0,sticky="we")


    def refresh_captcha(self):
        self.captcha_entry.delete(0,"end")
        image = self.generate_pic()
        self.captcha_label.config(image=image)
        self.captcha_label.image=image

    def generate_text(self):
        self.captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        return self.captcha

    def generate_pic(self):
        text = self.generate_text()

        font = ImageFont.truetype("arial.ttf",size=20)

        img = Image.new("RGB", (160,50), 'white')
        draw = ImageDraw.Draw(img)

        for _ in range(5):
            draw.line((random.randint(0,150),
                        random.randint(0,50),
                        random.randint(0,150),
                        random.randint(0,50)),
                       fill="gray",
                       width=1)


        for _ in range(150):
            draw.point((random.randint(0,150),
                       random.randint(0,50)),
                       fill="lightgray",)
        x_offset = 15
        for char in text:
            draw.text((x_offset,
                       random.randint(10,20)),
                      char,
                      fill="black",
                      font=font)
            x_offset += 28

        return ImageTk.PhotoImage(img)

    def get(self):
        return self.captcha_entry.get()

    def get_captcha(self):
        return self.captcha

    def reset(self):
        self.captcha_entry.delete(0,"end")

