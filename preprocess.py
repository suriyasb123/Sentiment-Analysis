import nltk

nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('punkt')
nltk.download('punkt_tab')

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import re

def process_review(review):
    review_lower=review.lower()
    text=re.sub(r"n't\b"," not", review_lower)
    text=re.sub(r"[^a-z\s]","",text)
    text=re.sub(r"\s+", " ", text).strip()
    
    words=word_tokenize(text)
    
    stop_words=set(stopwords.words("english"))- {"not","no","nor"}
    stop_words_removed=[word for word in words if word not in stop_words]
    
    lemmatizer= WordNetLemmatizer()
    lemmatized_tokens=[lemmatizer.lemmatize(token,pos='n') for token in stop_words_removed] #pos= parts of speech(noun,verb,adj)
    
    return " ".join(lemmatized_tokens)

if __name__=="__main__":
    print(process_review('The product works very well!!!'))