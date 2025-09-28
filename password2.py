class Password:
    def __init__(self):
        self.rules = {
            "Make it at least eight chracters long.": lambda s: len(s) >= 8,
            "Add at least one uppercase letter.": lambda s: any(c.isupper() for c in s),
            "Add at least on lowercase letter.": lambda s: any(c.islower() for c in s),
            "Add at least one number": lambda s: any(c.isdigit() for c in s),
            "Add at least one special character": lambda s: any(not c.isalnum() for c in s)
        }
    def check(self, password):
        hints = [hint for hint, test in self.rules.items() if not test(password)]
        if not hints:
            return "Strong", []
        else:
            return "Weak/Moderate", hints
        
def main():
    pwd_checker = Password()

    while True:
        password = input("Enter your password: ")
        strength, hints = pwd_checker.check(password)
        print("Password strength", strength)

        if not hints:
            print("Your pass is strong!")
            break
        else:
            print("Tips to imrpove your password:")
            for hint in hints:
                print("-", hint)
            print("Try again.\n")

if __name__ == "__main__":
    main()
    

