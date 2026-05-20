import time # time module is used for timing the typing test
import random # random module is used to select a random sentence for the typing test

# List of sentences for the typing test
sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is a powerful programming language.",
    "Typing speed tests help improve your typing skills.",
    "Practice makes perfect when it comes to typing.",
    "Focus on accuracy as well as speed."
]

def measure_accuracy(user_input, original_sentence):
    user_words = user_input.split()
    original_words = original_sentence.split()
    
    correct_words = sum(1 for u, o in zip(user_words, original_words) if u == o)
    total_words = len(original_words)
    
    accuracy = (correct_words / total_words) * 100
    return accuracy

def typing_test():
    # Select a random sentence from the list
    sentence = random.choice(sentences)
    
    print("Type the following sentence as fast as you can:")
    print(sentence)

    input("Press Enter when you're ready to start...")

    # Start the timer
    start_time = time.time() # Measure the start time in seconds since the epoch
    
    # Get user input
    user_input = input("\nYour input:\n")
    
    # End the timer
    end_time = time.time() # Measure the end time in seconds since the epoch
    
    # Calculate time taken and words per minute (WPM)
    time_taken = end_time - start_time
    words_typed = len(user_input.split(" "))
    wpm = (words_typed / time_taken) * 60 
    
    # Check if the user's input matches the original sentence
    print("\nResults:")
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words typed: {words_typed}")
    accuracy = measure_accuracy(user_input, sentence)
    print(f"Your typing accuracy is {accuracy:.2f}%.")

    if user_input == sentence:
        print(f"Great job! Your typing speed is {wpm:.2f} WPM.")
    else:
        print(f"Oops! The correct sentence was: '{sentence}'")
        print(f"Your typing speed is {wpm:.2f} WPM, but accuracy needs improvement.")


if __name__ == "__main__":
    typing_test()