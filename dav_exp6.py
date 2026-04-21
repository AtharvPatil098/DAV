import nltk
#nltk.download('punkt')
#nltk.download('all')

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from textblob import TextBlob, Word

#nltk.download('wordnet')

text = """
Thomas A. Anderson is a man living two lives. By day, he is an average 
computer programmer, and by night, he is a hacker known as Neo. Neo has 
always questioned his reality, but the truth is far beyond his 
imagination.
Neo finds himself targeted by the police when he is contacted by 
Morpheus, a legendary computer hacker branded a terrorist by the 
government. Morpheus awakens Neo to the real world—a ravaged wasteland
where most of humanity has been captured by a race of machines. These 
machines live off of body heat and electrochemical energy, imprisoning 
human minds within an artificial reality known as the Matrix. As a rebel 
against the machines, Neo must return to the Matrix and confront the 
Agents: super-powerful computer programs devoted to snuffing out Neo and 
the entire human resistance.
"""
parser = PlaintextParser.from_string(text, Tokenizer("english"))
summarizer = LsaSummarizer()
summary = summarizer(parser.document, 2)

print("Summary: ")
print(" ".join(str(sentence) for sentence in summary))

blob = TextBlob(text)
keywords = {word.lemmatize() for word in blob.words if len(word)>3}

print("\nKeywords: ")
print(", " .join(sorted(keywords)))
