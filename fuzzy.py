from fuzzywuzzy import fuzz

#pip install python-Levenshtein
#fuzzywuzzy
a="mern is very useful it is used for webdevelopment and works very efficiently"
b="mern is very powerful"

score=fuzz.partial_ratio(a.lower(),b.lower())

print(score)
