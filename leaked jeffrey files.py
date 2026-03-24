import webbrowser
import time

# Set the number of tabs to open
num_tabs = 75

for _ in range(num_tabs):
    webbrowser.open_new_tab('https://www.google.com')
    time.sleep(0.1)  # small delay helps prevent browser overload

print(f"Opened {num_tabs} tabs.")
