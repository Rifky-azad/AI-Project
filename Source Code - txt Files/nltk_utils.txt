import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.stem.porter import PorterStemmer

# Download necessary NLTK data files
nltk.download('punkt')
nltk.download('wordnet')

# Create global instances of stemmer and lemmatizer
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

def tokenize(sentence):
    """
    Split sentence into array of words/tokens.
    A token can be a word or punctuation character, or number.
    
    Args:
    sentence (str): The sentence to tokenize.
    
    Returns:
    list: List of tokens.
    """
    return nltk.word_tokenize(sentence)

def stem(word):
    """
    Lemmatize the word to find its root form.
    Examples:
    words = ["organize", "organizes", "organizing"]
    words = [stem(w) for w in words]
    -> ["organize", "organize", "organize"]
    
    Args:
    word (str): The word to lemmatize.
    
    Returns:
    str: The lemmatized root form of the word.
    """
    return lemmatizer.lemmatize(word.lower())  # Use the global lemmatizer instance

def bag_of_words(tokenized_sentence, words):
    """
    Return bag of words array:
    1 for each known word that exists in the sentence, 0 otherwise.
    Example:
    sentence = ["hello", "how", "are", "you"]
    words = ["hi", "hello", "I", "you", "bye", "thank", "cool"]
    bog   = [  0 ,    1 ,    0 ,   1 ,    0 ,    0 ,      0]
    
    Args:
    tokenized_sentence (list): The sentence to process.
    words (list): List of all words in the model vocabulary.
    
    Returns:
    np.ndarray: Bag of words vector.
    """
    # Lemmatize each word in the tokenized sentence
    sentence_words = [stem(word) for word in tokenized_sentence]
    # Initialize bag with 0 for each word in the vocabulary
    bag = np.zeros(len(words), dtype=np.float32)
    for idx, w in enumerate(words):
        if w in sentence_words: 
            bag[idx] = 1

    return bag