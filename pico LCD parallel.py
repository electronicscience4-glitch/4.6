from machine import Pin
from time import sleep
import time
class LCD_16x2: # LCD ڕێکخستنی
    def __init__(self, rs_pin=26, en_pin=19, d4_pin=13, d5_pin=6,
                        d6_pin=5, d7_pin=11, cols=16, rows=2):
        self.rs = Pin(rs_pin, Pin.OUT)
        self.en = Pin(en_pin, Pin.OUT)
        self.d4 = Pin(d4_pin, Pin.OUT)
        self.d5 = Pin(d5_pin, Pin.OUT)
        self.d6 = Pin(d6_pin, Pin.OUT)
        self.d7 = Pin(d7_pin, Pin.OUT)
        self.cols = cols
        self.rows = rows
        self.data_pins = [self.d4, self.d5, self.d6, self.d7]
        self._init_lcd()
    
    def _pulse_enable(self):
        self.en.value(1)
        sleep(0.0001)
        self.en.value(0)
        sleep(0.0001)
    
    def _send_4bits(self, data):
        for i in range(4):
            self.data_pins[i].value((data >> i) & 1)
        self._pulse_enable()
    
    def _send_byte(self, data, mode):
        self.rs.value(mode)
        self._send_4bits(data >> 4)
        self._send_4bits(data & 0x0F)
    
    def _init_lcd(self):
        sleep(0.05)
        self.rs.value(0)
        self.en.value(0)
        # دەستپێکردن
        for _ in range(3):
            self._send_4bits(0x03)
            sleep(0.005)
        self._send_4bits(0x02)
        # ڕێکخستن
        self.command(0x28)  # 4-bit, 2 lines, 5x8
        self.command(0x0C)  # Display on, cursor off
        self.command(0x06)  # Entry mode
        self.clear()
    
    def command(self, cmd):
        self._send_byte(cmd, 0)
    
    def write_char(self, char):
        self._send_byte(ord(char), 1)
    
    def clear(self):
        self.command(0x01)
        sleep(0.002)
    
    def set_cursor(self, col, row):
        offsets = [0x00, 0x40, 0x14, 0x54]
        if row < self.rows:
            self.command(0x80 | (col + offsets[row]))
    
    def print(self, text, row=0, col=0):
        self.set_cursor(col, row)
        for char in text:
            self.write_char(char)

lcd = LCD_16x2() # دروستکردنی بەرنامەی LCD

def display_message():
    """نیشاندانی نامە لەسەر LCD"""
    lcd.print("Sangar Mawaty", 0, 0) # ڕیزی یەکەم
    lcd.print("Hello World!", 1, 0) # ڕیزی دووەم
lcd.print("Sangar Mawaty", 0, 0) # نیشاندانی نامەی دەستپێک
lcd.print("Loading...", 1, 0)
sleep(2)
try:
    while True:
        try:
            # نیشاندانی نامە بەردەوام
            display_message()
            sleep(2)
        except OSError as e:
            lcd.clear()
            lcd.print("Error", 0, 0)
            lcd.print("Check System", 1, 0)
            sleep(2)
            
except KeyboardInterrupt:
    lcd.clear()
    lcd.print("System Stopped", 0, 0)
    lcd.print("Goodbye!", 1, 0)
    print("سیستەم کۆتایی هات")