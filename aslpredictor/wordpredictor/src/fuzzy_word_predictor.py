import os
import json
from fuzzywuzzy import fuzz, process

class FuzzyWordPredictor:
    def __init__(
            self,
            dataset_path=r"wordpredictor\src\data\segmented_dataset\\",
            score_threshold=80,
            max_results=10
        ):
        self.dataset_path = dataset_path
        self.score_threshold = score_threshold
        self.max_results = max_results
        self.full_dataset = {}
        self.max_frequency = 0
        self.current_word_list = {}
        
        self.load_datasets()
    
    def load_datasets(self):
        """Loads all segmented JSON files into memory for faster access."""
        print("\n\nLoading datasets...")
        for letter in "abcdefghijklmnopqrstuvwxyz":
            try:
                with open(f"{self.dataset_path}{letter}_unigram_freq.json", "r") as file:
                    self.full_dataset[letter] = json.load(file)
                print(f"Loaded dataset for letter: {letter}")
            except FileNotFoundError:
                print(f"Warning: No dataset found for letter {letter}")
        
    def _select_dataset(self, letter):
        """Select the word frequency dictionary for the given starting letter."""
        return self.full_dataset.get(letter, {})
    
    def _calculate_score(self, word, fuzz_score):
        """Calculate a weighted score combining fuzzy ratio and frequency."""
        freq = self.current_word_list.get(word, 0)
        freq_norm = (freq / self.max_frequency) * 100 if self.max_frequency else 0
        return (fuzz_score * 0.6) + (freq_norm * 0.4)
    
    def find_matches(self, input_str, max_results=10):
        """Return best matches using both prefix and fuzzy logic."""
        if input_str:
            return []

        first_letter = input_str[0].lower()
        self.current_word_list = self._select_dataset(first_letter)

        if not self.current_word_list:
            return []

        self.max_frequency = max(self.current_word_list.values())

        # Prefix matches
        prefix_matches = [word for word in self.current_word_list if word.startswith(input_str)]

        # Remaining words for fuzzy matching
        remaining_words = [word for word in self.current_word_list if word not in prefix_matches]
        fuzzy_matches = process.extractBests(
            input_str,
            remaining_words,
            scorer=fuzz.partial_ratio,
            score_cutoff=self.score_threshold,
            limit=max_results * 2
        )

        # Combine and score
        all_matches = []
        for word in prefix_matches:
            all_matches.append((word, self._calculate_score(word, 100)))
        for word, fuzz_score in fuzzy_matches:
            all_matches.append((word, self._calculate_score(word, fuzz_score)))

        sorted_matches = sorted(
            all_matches,
            key=lambda x: (-x[1], -self.current_word_list[x[0]], len(x[0]))
        )

        sorted_matches = [
            {"word": match[0], "frequency": self.current_word_list[match[0]]}
            for match in sorted_matches
        ]
        return sorted_matches[:max_results]
