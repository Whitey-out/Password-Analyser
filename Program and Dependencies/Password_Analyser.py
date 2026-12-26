import string
import random
import itertools

characters = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation

def Password_Analyser():
    password = input('Enter the password to analyse -> Password: ')

    if Search_Common_Passwords(password):
        print('Password is too common, rating: 0/8')
        return

    score = Password_Scorer(password)

    if score < 4:
        rating = 'insufficient'
    elif score >= 4 and score <= 6:
        rating = 'mediocore'
    else:
        rating = 'strong'

    crack_text = Password_Crack_Time(password)

    print(f'Analysing password: {password}...')
    print(f'Password analysed! Password is deemed to be {rating}! With a rating of {score}/8')
    print(f'Your password would take {crack_text} to crack! (Assuming sufficient complexity)')



def Password_Scorer(password):
    score = 0
    
    upper = any([1 if c in string.ascii_uppercase else 0 for c in password])
    lower = any([1 if c in string.ascii_lowercase else 0 for c in password])
    digits = any([1 if c in string.digits else 0 for c in password])
    punc = any([1 if c in string.punctuation else 0 for c in password])
    
    if upper:
        score += 1
    if lower:
        score += 1
    if digits:
        score += 1
    if punc:
        score += 1

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    
    S_char = len([1 if c in string.digits else 0 for c in password]) + len([1 if c in string.punctuation else 0 for c in password])
    
    if S_char >= 3:
        score += 1
    if S_char >= 5:
        score += 1

    return score



def Password_Crack_Time(password, process_speed = 'fast'):

    if process_speed == 'fast':
        time_to_crack = pow(len(characters), len(password))/(2 * 5 * 10**9)
    else:
        time_to_crack = pow(len(characters), len(password))/(2 * 10**7)

    if time_to_crack < 60:
        crack_text = f'{round(time_to_crack)} s'
    elif time_to_crack >= 60 and time_to_crack < 3600:
        crack_text = f'{round(time_to_crack / 60)} m'
    elif time_to_crack >= 3600 and time_to_crack < 86400:
        crack_text = f'{round(time_to_crack / 3600)} h'
    elif time_to_crack >= 86400 and time_to_crack < 31536000:
        crack_text = f'{round(time_to_crack / 86400)} days'
    elif time_to_crack >= 31536000 and time_to_crack < (31536000 * 10**9):
        crack_text = f'{round(time_to_crack / 31536000)} years'
    else:
        crack_text = f'over a billion years'

    return crack_text


def Search_Common_Passwords(password):

    with open('common_passwords.csv', 'r') as file:
        passwords = file.readlines()
        if password+'\n' in passwords:
            return True
        return False



def Password_Generator():
    score = 0

    while score < 8:

        password_length = int(random.randrange(16, 24))
        generated_password = ''.join(random.choices(characters, k=password_length))
        score = Password_Scorer(generated_password)

    print(f'Generated password is: {generated_password}')



def Password_Cracker():
    password = input('Choose your password to crack: ')

    crack_text = Password_Crack_Time(password, 'slow')
    confirm = input(f'Your password would take approximately {crack_text} to crack! Are you sure you want to attempt to crack it? [y/n]: ')
    
    if confirm == 'y':

        checker = Search_Common_Passwords(password)

        if checker == True:
            print("Password was found in a common password's list")
            return

        attempts = 0

        for length in range(1, len(password) + 1):
            for combination in itertools.product(characters, repeat=length):
                guess = ''.join(combination)
                attempts += 1

                if guess == password:
                    print(f'Password found: {guess} \nAttempts: {attempts}')
                    return
        print("Password wasn't found")
        
    else:
        print('Aborting process...')
        return




def Selection_Menu():
    print('Select one of the following options: \n')
    print('1. Analyse a password.\n2. Generate a passowrd.\n3. Attempt to crack a password.\n')
    option = int(input('Select an option: '))
    print('')

    if option == 1:
        Password_Analyser()
    if option == 2:
        Password_Generator()
    if option == 3:
        Password_Cracker()
    



if __name__ == '__main__':
    Selection_Menu()

print('')



