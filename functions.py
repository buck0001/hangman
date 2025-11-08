import random

WORDFILE = "words.txt"

def get_random_word():
    """Get a random word from the wordlist using no extra memory."""
    num_words_processed = 0
    curr_word = None
    f = open(WORDFILE, 'r') 
    for word in f:
        if len(word)>=5:
            word = word.strip().lower()
            num_words_processed += 1
            if random.randint(1, num_words_processed) == 1:
                curr_word = word
    return curr_word