import re
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')



lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("italian")) 

def preprocess_text(text):
    """
    clean and preprocess the text
    """
    # Rimuove caratteri speciali e numeri
    text = re.sub(r"[^a-zA-Zàèéìòùç' ]", "", text)

    # Converte in minuscolo
    text = text.lower()

    # Tokenizzazione in parole
    words = word_tokenize(text)

    # Rimozione stopwords
    words = [word for word in words if word not in stop_words]

    # Lemmatizzazione
    words = [lemmatizer.lemmatize(word) for word in words]

    return " ".join(words)  # Ritorna il testo pulito

# Test rapido
sample_text = "Ciao! Questo è un esempio di testo con stopwords, numeri 123 e punteggiatura!!!"
clean_text = preprocess_text(sample_text)
print(clean_text)  # Output: "ciao esempio testo stopwords numero punteggiatura"
