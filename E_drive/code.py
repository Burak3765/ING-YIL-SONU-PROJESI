import time
import board
import busio
import digitalio
import usb_hid

from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

import adafruit_pcf8574
import adafruit_character_lcd.character_lcd as character_lcd

#buzzer
buzzer = digitalio.DigitalInOut(board.GP21)
buzzer.direction = digitalio.Direction.OUTPUT

# ================= HID =================
kbd = Keyboard(usb_hid.devices)

def send_key(key):
    kbd.press(key)
    time.sleep(0.03)
    kbd.release(key)

# ================= I2C =================
i2c = busio.I2C(board.GP5, board.GP4)
while not i2c.try_lock():
    pass
i2c.unlock()

# ================= LCD ADDRESSES =================
LCD1_ADDR = 0x27  # status
LCD2_ADDR = 0x25  # selected artist (HER ZAMAN AÇIK)
LCD3_ADDR = 0x26  # playing

pcf1 = adafruit_pcf8574.PCF8574(i2c, address=LCD1_ADDR)
pcf2 = adafruit_pcf8574.PCF8574(i2c, address=LCD2_ADDR)
pcf3 = adafruit_pcf8574.PCF8574(i2c, address=LCD3_ADDR)

def setup_lcd(pcf):
    bl = pcf.get_pin(3)
    bl.direction = digitalio.Direction.OUTPUT
    bl.value = True

    rs = pcf.get_pin(0)
    en = pcf.get_pin(2)
    d4 = pcf.get_pin(4)
    d5 = pcf.get_pin(5)
    d6 = pcf.get_pin(6)
    d7 = pcf.get_pin(7)

    for p in (rs, en, d4, d5, d6, d7):
        p.direction = digitalio.Direction.OUTPUT

    return character_lcd.Character_LCD_Mono(rs, en, d4, d5, d6, d7, 16, 2)

lcd1 = setup_lcd(pcf1)
lcd2 = setup_lcd(pcf2)
lcd3 = setup_lcd(pcf3)

# ================= LCD INIT =================
lcd1.clear()
lcd1.message = "Selected Song:\nNot selected"

lcd2.message = "Selected Artist:\nNot selected"  

lcd3.clear()

# ================= BUTTONS =================
def btn(pin):
    b = digitalio.DigitalInOut(pin)
    b.direction = digitalio.Direction.INPUT
    b.pull = digitalio.Pull.UP
    return b


btnStart = btn(board.GP18)
btnPause = btn(board.GP19)
btnCircuitBreaker = btn(board.GP20)

btn1 = btn(board.GP6)
btn2 = btn(board.GP7)
btn3 = btn(board.GP8)
btn4 = btn(board.GP9)
btn5 = btn(board.GP10)
btn6 = btn(board.GP11)
btn7 = btn(board.GP12)
btn8 = btn(board.GP13)
btn9 = btn(board.GP14)
btn10 = btn(board.GP15)

btns1 = btn(board.GP16)
btns2 = btn(board.GP17)
def pressed(b):
    return not b.value


valueArtist = 0
valueSong = 0
finalValue = 0

isPaused = False

selectedLetter = ""





# ================= MAIN =================
while True:
    
    if pressed(btn1):
        
        lcd2.cursor_position(0 , 1)
       
        lcd2.message = "Megadeth        "
        valueArtist = 2
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btn2):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Death           "
        valueArtist = 3
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        

    if pressed(btn3):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Alexi Laiho     "
        valueArtist = 5
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btn4):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Dream Theater   "
        valueArtist = 7
        time.sleep(0.3)
        
    if pressed(btn5):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "AvengedSevenfold"
        valueArtist = 11
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btn6):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Metallica       "
        valueArtist = 13
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
    
    if pressed(btn7):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Iron Maiden     "
        artistValue = 17
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btn8):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Black Sabath    "
        valueArtist = 19
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btn9):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Linkin Park     "
        valueArtist = 23
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btn10):
        lcd2.cursor_position(0 , 1)
        lcd2.message = "Jimi Hendrix     "
        valueArtist = 29
       
       
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
    
    if pressed(btns1):
        lcd1.message = "\nTrack 1         "
        valueSong = 1
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
    
    if pressed(btns2):
        lcd1.message = "\nTrack 2         "
        valueSong = 2
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btnStart):
        finalValue = valueArtist * valueSong
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        finalValue = valueSong * valueArtist
        if finalValue == 0:
            lcd3.message = "Song cannot be \n played"
            time.sleep(1.3)
            lcd3.clear()
            continue
        
        lcd3.message = "Playing:        "
        lcd3.cursor_position(0 , 1)
        lcd3.message = str(finalValue)
        
        
    
        time.sleep(0.3)
           
    if pressed(btnPause):
        if isPaused == False:
            isPaused = True
            lcd3.message = "Song paused     "
        else:
            isPaused = False
            lcd3.message = "Playing:        \nTest"
                   
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    if pressed(btnCircuitBreaker):
        valueArtist = 0
        valueSong = 0
        finalValue = 0
        
        lcd1.message = "Selected Song:\nNot selected"
        lcd2.message = "Selected Artist:\nNot selected"
        
        buzzer.value = True
        time.sleep(0.1)
        buzzer.value = False
        time.sleep(0.3)
        
    
   