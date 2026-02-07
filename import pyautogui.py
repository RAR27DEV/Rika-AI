import pyautogui 
import keyboard 
import time 

# Loop ini untuk menjalankan program di latar belakang 
# Timer start dan stop memastikan bahwa penekanan satu tombol 
# hanya menghasilkan satu koordinat yang teridentifikasi

stop = 0 

while  True : 
    start = time.time() 
    # Dapatkan koordinat penunjuk mouse atau kursor setiap kali tombol 'z' ditekan 
    if keyboard.is_pressed( 'z' ) and (start - stop) > 1 : 
        # Dapatkan koordinat X dan Y dari penunjuk mouse atau kursor
         position = pyautogui.position() 
         print (position) 
         stop = time.time()