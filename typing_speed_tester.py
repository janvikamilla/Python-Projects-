
import time

print("===== TYPING SPEED TESTER =====")

sentence = "Python is a powerful programming language"

print("\nType this sentence:")
print(sentence)

input("\nPress Enter when ready...")

start = time.time()

typed = input("\nStart typing: ")

end = time.time()

time_taken = end - start

words = len(typed.split())
speed = (words / time_taken) * 60

print("\n===== YOUR RESULT =====")
print("Time Taken:", round(time_taken, 2), "seconds")
print("Typing Speed:", round(speed, 2), "WPM")

if typed == sentence:
    print("Accuracy: 100%")
else:
    print("Accuracy: Not perfect. Keep practicing!")

print("Test completed!")
