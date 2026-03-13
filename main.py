from spellchecker import SpellChecker

def main():
    print("Spell Checker")
    print()
    
    dictionary = [
        "hello", "world", "python", "programming", "computer", "science",
        "algorithm", "data", "structure", "machine", "learning", "artificial",
        "intelligence", "software", "development", "application", "system",
        "network", "database", "security", "cloud", "technology"
    ]
    
    checker = SpellChecker()
    
    print("Loading dictionary...")
    checker.load_dictionary(dictionary)
    print(f"Dictionary loaded with {len(dictionary)} words")
    print()
    
    print("Checking individual words:")
    test_words = ["hello", "helo", "wrld", "python", "machne"]
    
    for word in test_words:
        is_correct = checker.is_correct(word)
        if is_correct:
            print(f"  {word} - Correct")
        else:
            suggestions = checker.suggest(word, max_suggestions=3)
            print(f"  {word} - Incorrect. Suggestions: {', '.join(suggestions)}")
    print()
    
    print("Checking text:")
    text = "helo wrld from python programing. machne lerning is amazng."
    print(f"Text: {text}")
    print()
    
    results = checker.check_text(text)
    
    print("Results:")
    for result in results:
        if not result['is_correct']:
            suggestions_str = ', '.join(result['suggestions'][:3])
            print(f"  {result['word']} -> Suggestions: {suggestions_str}")
    print()
    
    print("Adding custom word to dictionary...")
    checker.add_word("amazng")
    print("Checking 'amazng' again:")
    print(f"  amazng - {'Correct' if checker.is_correct('amazng') else 'Incorrect'}")
    print()
    
    print("Spell check summary:")
    correct_count = sum(1 for r in results if r['is_correct'])
    incorrect_count = len(results) - correct_count
    print(f"  Total words: {len(results)}")
    print(f"  Correct: {correct_count}")
    print(f"  Incorrect: {incorrect_count}")

if __name__ == "__main__":
    main()
