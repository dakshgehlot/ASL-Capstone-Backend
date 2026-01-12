import re
import json

class RegexWordPredictor:
    def __init__(self, dataset_path=r"wordpredictor\src\data\segmented_dataset\\"):
        """Initializes the class by loading all segmented JSON files into a dictionary."""
        self.dataset_path = dataset_path
        self.full_dataset = {}
        self.load_datasets()
    
    def load_datasets(self):
        """Loads all segmented JSON files into memory for faster access."""
        print("Loading datasets...")
        for letter in "abcdefghijklmnopqrstuvwxyz":
            try:
                with open(f"{self.dataset_path}{letter}_unigram_freq.json", "r") as file:
                    self.full_dataset[letter] = json.load(file)
                print(f"Loaded dataset for letter: {letter}")
            except FileNotFoundError:
                print(f"Warning: No dataset found for letter {letter}")
    
    def select_dataset(self, letter):
        """Returns the dataset corresponding to the given letter."""
        return self.full_dataset.get(letter, {})

    def create_pattern(self, input_str):
        """Builds a regex pattern for word matching."""
        pattern = f'^{input_str}[a-z]*$'
        return re.compile(pattern, re.IGNORECASE)
    
    def find_matches(self, input_str, max_results=10):
        """Finds matching words using the dataset segmented by first letter."""
        if not input_str:
            print("Error: Empty input string provided.")
            return []

        first_letter = input_str[0].lower()
        word_list = self.select_dataset(first_letter)
        
        if not word_list:
            print(f"No dataset found for letter '{first_letter}'.")
            return []

        pattern = self.create_pattern(input_str)
        matches = [word for word in word_list if pattern.match(word)]
        
        print(f"Found {len(matches)} matches for input '{input_str}'.")

        sorted_matches = sorted(
            matches,
            key=lambda x: -word_list.get(x, 0)  # Sort by frequency (desc)
        )

        results = [{"word": match, "frequency": word_list.get(match, 0)} for match in sorted_matches[:max_results]]
        return results

    # def test(self, input_str):
    #     """Runs a test query and prints results."""
    #     print(f"\nTesting input: {input_str}")
    #     print("=" * 20)
    #     matches = self.find_matches(input_str)
        
    #     if matches:
    #         for match in matches:
    #             print(f"{match['word']}")
    #     else:
    #         print("No matches found.")
    #     print()

# # Example Usage:
# if __name__ == "__main__":
#     predictor = RegexWordPredictor()
#     predictor.test("app")
