import time
from random_word import RandomWords

r = RandomWords()

def generate_words(num=25):
    words = []
    attempts = 0

    while len(words) < num:
        w = r.get_random_word()

        # Sometimes the API returns None — skip it and retry
        if w is not None:
            words.append(w)
        else:
            attempts += 1
            if attempts > 50:
                raise RuntimeError("Too many failed attempts getting random words.")

    return words

def type_test():
    test_words = generate_words(25)
    passage = " ".join(test_words)

    print("\nType the following words:\n")
    print(passage)
    print("\nPress ENTER to start...")
    input()

    start = time.time()
    typed = input("\nStart typing:\n")
    end = time.time()

    elapsed = end - start
    wpm = (len(typed.split()) / (elapsed / 60))

    # accuracy (character-based)
    correct_chars = sum(1 for a, b in zip(typed, passage) if a == b)
    accuracy = (correct_chars / len(passage)) * 100

    print("\n--- Results ---")
    print(f"Time: {elapsed:.2f}s")
    print(f"WPM: {wpm:.2f}")
    print(f"Accuracy: {accuracy:.2f}%")
    print(f"Raw Input: {typed}")

type_test()