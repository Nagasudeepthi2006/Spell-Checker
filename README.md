# Spell Checker

A spell checker using Levenshtein distance algorithm for word suggestions.

## Features
- Check if word is spelled correctly
- Suggest corrections based on edit distance
- Check entire text and identify misspelled words
- Add/remove words from dictionary
- Configurable suggestion count and max distance
- Case-insensitive checking

## Project Structure
```
SpellChecker/
├── editdistance.py  # Levenshtein distance algorithm
├── spellchecker.py  # Main spell checker class
├── main.py         # Example usage
├── requirements.txt
└── README.md
```

## Usage

Run the example:
```bash
python main.py
```

Use in your code:
```python
from spellchecker import SpellChecker

# Create spell checker
checker = SpellChecker()

# Load dictionary
words = ["hello", "world", "python", "programming"]
checker.load_dictionary(words)

# Check single word
is_correct = checker.is_correct("hello")

# Get suggestions for misspelled word
suggestions = checker.suggest("helo", max_suggestions=3)

# Check entire text
text = "helo wrld from python"
results = checker.check_text(text)

for result in results:
    if not result['is_correct']:
        print(f"{result['word']} -> {result['suggestions']}")

# Add word to dictionary
checker.add_word("newword")

# Remove word from dictionary
checker.remove_word("oldword")
```

## How It Works

### Levenshtein Distance
Calculates minimum edits needed to transform one word to another
- Insertions
- Deletions
- Substitutions

### Suggestion Algorithm
1. Calculate edit distance between misspelled word and all dictionary words
2. Filter words within max distance threshold
3. Sort by distance (closest first)
4. Return top N suggestions

### Text Checking
1. Split text into words
2. Clean punctuation
3. Check each word
4. Generate suggestions for misspelled words

## Parameters

### suggest()
- max_suggestions: Number of suggestions to return (default: 5)
- max_distance: Maximum edit distance to consider (default: 2)

## Time Complexity
- is_correct: O(1) using set lookup
- suggest: O(n * m * k) where n is dictionary size, m is word length, k is dict word length
- check_text: O(w * n * m * k) where w is word count in text

## Space Complexity
- O(d) where d is dictionary size
- O(m * k) for edit distance calculation
