import re
pattern = re.compile(f"^{partial_input}[a-z]*$")
suggestions = []
for word in dictionary:
    if pattern.match(word):
        suggestions.append(word)


from fuzzywuzzy import process
matches = process.extract(
    partial_input,
    dictionary.keys(),
    limit=5
)


from fuzzywuzzy import fuzz
print(fuzz.ratio("res", "rest")) # returns 86
print(fuzz.ratio("res", "rescue")) # returns 67



