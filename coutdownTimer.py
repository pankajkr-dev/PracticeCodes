import time

def countdown(t):
    # Loop until the time reaches 0
    while t > 0:
        # divmod calculates the quotient and remainder
        mins, secs = divmod(t, 60)
        
        # Format the time as MM:SS
        timer = '{:02d}:{:02d}'.format(mins, secs)
        
        # Print the timer and overwrite the current line
        print(timer, end="\r")
        
        # Wait for one second
        time.sleep(1)
        
        # Decrement the time
        t -= 1

    print('Time is up!! 🚀')

# Get input from the user
try:
    t = input("Enter the time in seconds: ")
    countdown(int(t))
except ValueError:
    print("Please enter a valid integer.")
