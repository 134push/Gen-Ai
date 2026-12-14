## Countdown Time
import time
counting_number = int(input("enter a number : "))

while counting_number > 0:
    print(f"\r{counting_number}",end="",flush=True)
    counting_number -= 1
    time.sleep(0.8)

print("Blast Off!")