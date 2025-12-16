from collections import Counter

class ValidationError(Exception):
    pass

def upd_word_counts(sentence: str, word_counts: Counter = None, *, to_upper: bool = False) -> Counter:
    """
    Update word counts in a Counter object based on words in the input sentence.
    
    Args:
        sentence: String to be split into words and counted
        word_counts: Existing Counter object with previous word counts
        to_upper: If True, convert all words to uppercase and validate existing counts
    
    Returns:
        Updated Counter object with new word counts
        
    Raises:
        ValidationError: If to_upper=True and existing counts contain lowercase letters
        TypeError: If to_upper is passed as a positional argument
    
    >>> upd_word_counts('That that exists exists in that that that that exists exists in', to_upper = True) 
    Counter({'THAT': 6, 'EXISTS': 4, 'IN': 2})

    >>> upd_word_counts('du du du du po le du do pre du du i do za du du', Counter(['po','le'])) 
    Counter({'du': 9, 'po': 2, 'le': 2, 'do': 2, 'pre': 1, 'i': 1, 'za': 1})

    >>> upd_word_counts('du du du du po le du do pre du du i do za du du', Counter(['po','le']), True) 
    Traceback (most recent call last):
     ...
    TypeError: upd_word_counts() takes from 1 to 2 positional arguments but 3 were given

    >>> upd_word_counts('du du du du po le du do pre du du i do za du du', Counter(['PO','LE']), to_upper = True) 
    Counter({'DU': 9, 'PO': 2, 'LE': 2, 'DO': 2, 'PRE': 1, 'I': 1, 'ZA': 1})

    >>> all_words = Counter(('a','b','c','a')); upd_word_counts('du du du du po le du do pre du du i do za du du', all_words, to_upper = True) 
    Traceback (most recent call last):
     ...
    ValidationError
    
    >>> all_words = Counter(('A','B','C','A')); upd_word_counts('du du du du po le du do pre du du i do za du du', all_words, to_upper = True) 
    Counter({'DU': 9, 'DO': 2, 'A': 2, 'PO': 1, 'LE': 1, 'PRE': 1, 'I': 1, 'ZA': 1, 'B': 1, 'C': 1})

    >>> all_words = Counter(('A','B','C','A')); upd_word_counts('du du du du po le du do pre du du i do za du du', all_words, to_upper = True) 
    Counter({'DU': 9, 'DO': 2, 'A': 2, 'PO': 1, 'LE': 1, 'PRE': 1, 'I': 1, 'ZA': 1, 'B': 1, 'C': 1})

    >>> print(all_words)
    Counter({'A': 2, 'B': 1, 'C': 1})
    """
    # Create a new Counter with the input word_counts if provided
    result = Counter(word_counts) if word_counts is not None else Counter()
        
    if to_upper:
        # Validate that all existing keys are uppercase
        if any(not key.isupper() for key in result.keys()):
            raise ValidationError()
        # Convert sentence to uppercase
        sentence = sentence.upper()
    
    # Split sentence into words and update counts
    words = sentence.split()
    
    # Create a new Counter with the correct order
    ordered_result = Counter()
    
    # First add the new words in the order they appear
    for word in words:
        ordered_result[word] += 1
        
    # Then add the existing words in their original order
    for word, count in result.items():
        ordered_result[word] += count
    
    return ordered_result

if __name__ == '__main__':
    import doctest
    doctest.testmod()