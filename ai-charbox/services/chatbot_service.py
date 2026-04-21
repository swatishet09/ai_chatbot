import nltk
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# nltk.download('punkt_tab')


corpus = """
Hi. Hello. Hey.
How are you? I am fine.
What is your name? I am a chatbot.
What can you do? I can answer questions.
Bye. Goodbye. See you later.
"""

sent_token=nltk.sent_tokenize(corpus.lower());

def clean_text(text):
    text=text.lower()
    text=''.join([char for char in text if char not in string.punctuation])
    return text

def get_response(user_input):
    user_input=clean_text(user_input)

    all_sentence=sent_token + [user_input]

    vectorizer=TfidfVectorizer()
    vectors =vectorizer.fit_transform(all_sentence)

    similarity=cosine_similarity(vectors[-1],vectors)
    idx=similarity.argsort()[0][-2]

    flat=similarity.flatten()
    flat.sort()
    score=flat[-2]

    if score == 0:
        return "Sorry , i don't understand"
    else:
        return sent_token[idx]