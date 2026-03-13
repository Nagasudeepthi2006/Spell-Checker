from editdistance import EditDistance

class SpellChecker:
    def __init__(self):
        self.dictionary = set()
        self.edit_distance = EditDistance()
    
    def load_dictionary(self, words):
        self.dictionary = set(word.lower() for word in words)
    
    def is_correct(self, word):
        return word.lower() in self.dictionary
    
    def suggest(self, word, max_suggestions=5, max_distance=2):
        word = word.lower()
        
        if self.is_correct(word):
            return [word]
        
        suggestions = []
        
        for dict_word in self.dictionary:
            distance = self.edit_distance.levenshtein(word, dict_word)
            if distance <= max_distance:
                suggestions.append((dict_word, distance))
        
        suggestions.sort(key=lambda x: (x[1], x[0]))
        return [word for word, dist in suggestions[:max_suggestions]]
    
    def check_text(self, text):
        words = text.split()
        results = []
        
        for word in words:
            clean_word = word.strip('.,!?;:"()[]{}')
            if clean_word:
                is_correct = self.is_correct(clean_word)
                results.append({
                    'word': word,
                    'clean_word': clean_word,
                    'is_correct': is_correct,
                    'suggestions': [] if is_correct else self.suggest(clean_word)
                })
        
        return results
    
    def add_word(self, word):
        self.dictionary.add(word.lower())
    
    def remove_word(self, word):
        self.dictionary.discard(word.lower())
