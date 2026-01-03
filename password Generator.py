import random
import string

def generate_password(length=12, use_uppercase=True, use_lowercase=True, 
                     use_digits=True, use_symbols=True):
    """
    Generate a random password with specified criteria.
    
    Args:
        length: Password length (default: 12)
        use_uppercase: Include uppercase letters
        use_lowercase: Include lowercase letters
        use_digits: Include numbers
        use_symbols: Include special characters
    
    Returns:
        Generated password string
    """
    chars = ''
    
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_lowercase:
        chars += string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation
    
    if not chars:
        raise ValueError("At least one character type must be selected")
    
    # Ensure at least one character from each selected type
    password = []
    if use_uppercase:
        password.append(random.choice(string.ascii_uppercase))
    if use_lowercase:
        password.append(random.choice(string.ascii_lowercase))
    if use_digits:
        password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))
    
    # Fill remaining length with random characters
    for _ in range(length - len(password)):
        password.append(random.choice(chars))
    
    # Shuffle to avoid predictable patterns
    random.shuffle(password)
    
    return ''.join(password)

def main():
    print("=== Password Generator ===\n")
    
    # Get user preferences
    try:
        length = int(input("Password length (default 12): ") or 12)
        if length < 4:
            print("Length should be at least 4 characters")
            length = 4
    except ValueError:
        length = 12
    
    use_upper = input("Include uppercase letters? (Y/n): ").lower() != 'n'
    use_lower = input("Include lowercase letters? (Y/n): ").lower() != 'n'
    use_digits = input("Include numbers? (Y/n): ").lower() != 'n'
    use_symbols = input("Include symbols? (Y/n): ").lower() != 'n'
    
    try:
        num_passwords = int(input("How many passwords to generate? (default 1): ") or 1)
    except ValueError:
        num_passwords = 1
    
    print("\n=== Generated Passwords ===")
    for i in range(num_passwords):
        password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
        print(f"{i+1}. {password}")

if __name__ == "__main__":
    main()