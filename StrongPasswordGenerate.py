import string
import secrets

class PasswordStrengthEvaluator:
    def __init__(self, password):
        self.password = password
        self.criteria = {
            "length": False,
            "uppercase": False,
            "lowercase": False,
            "digits": False,
            "special_chars": False,
            "no_repeats": True
        }
    
    def evaluate_strength(self):  
        self._check_length()  
        self._check_character_types()  
        self._check_repeated_chars()  
        return self._calculate_score()  

    def _check_length(self):  
        self.criteria["length"] = len(self.password) >= 12  

    def _check_character_types(self):  
        self.criteria["uppercase"] = any(c.isupper() for c in self.password)  
        self.criteria["lowercase"] = any(c.islower() for c in self.password)  
        self.criteria["digits"] = any(c.isdigit() for c in self.password)  
        self.criteria["special_chars"] = any(c in string.punctuation for c in self.password)  

    def _check_repeated_chars(self):  
        for i in range(len(self.password) - 2):  
            if self.password[i:i+3].count(self.password[i]) == 3:  
                self.criteria["no_repeats"] = False  
                break  

    def _calculate_score(self):  
        score = 0  
        for criterion in self.criteria.values():  
            if criterion:  
                score += 1  
        return score / len(self.criteria) * 100  

class PasswordGenerator:
    def __init__(self, length=12):
        self.length = length
        self.alphabet = string.ascii_letters + string.digits + string.punctuation

    def generate_strong_password(self):  
        while True:  
            password = ''.join(secrets.choice(self.alphabet) for _ in range(self.length))  
            evaluator = PasswordStrengthEvaluator(password)  
            if evaluator.evaluate_strength() >= 80:  
                return password  

def main():
    # Evaluate existing password
    existing_password = input("Enter password to evaluate: ")
    evaluator = PasswordStrengthEvaluator(existing_password)
    strength = evaluator.evaluate_strength()
    print(f"Password strength: {strength:.2f}%")

    # Generate strong password  
    generator = PasswordGenerator()  
    strong_password = generator.generate_strong_password()  
    print(f"Generated strong password: {strong_password}")  


if __name__ == "__main__":
    main()
