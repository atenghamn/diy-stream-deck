from machine import Pin
import time

# Define the buttons on GP14 and GP15 
button_configs = [
    {'pin_nr': 14, 'msg': 'TEAMS'},
    {'pin_nr': 15, 'msg': 'RIDER'}
]

buttons = []
for config in button_configs:
    btn = Pin(config['pin_nr'], Pin.IN, Pin.PULL_UP)
    buttons.append({'obj': btn, 'msg': config['msg']})

print("Stream Deck is ready")

while True:
    for button in buttons:
        # MicroPython return value() as 0 if the button is pressed 
        if button['obj'].value() == 0:
            print(button['msg'])
            time.sleep(0.3) # Debounce
    
    time.sleep(0.01) # Sparar ström