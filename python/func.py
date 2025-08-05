from collections import Counter

def non_repeating_characters(s):
    counts = Counter(s)
    result = []
    for character in s:
        if counts[character] == 1:
            result.append(character)
    return result    
        
print(non_repeating_characters("precious"))  