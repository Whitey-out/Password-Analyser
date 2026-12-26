






# Password Analyser

---

## Overview

A small python project that is capable of analysing passwords for security policies, generating secure passwords by validating their strength against a set of criterions, while providing a mock demonstration of a password cracker. This project was developed as an introduction to password security and builds upon NeuralNine's password strength checker.

---

## Key Features

- **Analysing Password Strength** — Through the use of a common passwords dictionary, and predefined criterions, the application is capable of providing insight in password security.
- **Generating Secure Passwords** — To generate a secure password the program chooses a random set of characters which includes the use of upper and lower case characters, along with digits and punctuation. Password length can range from 16-24 characters.
- **Password Cracking** — This provides a basic illustration (with statistics) of how long certain passwords are expected to take to crack (utilising brute-force python software), demonstrating the importance of password length and complexity.

## Technology Utilised

| Technology | Purpose |
|---|---|
| Python | Backend + Frontend development |
| Common Passwords list | Database |

#

---

## Installation

Simply install the 'Program and Dependencies' folder and run the python the 'Password_Analyser.py' file from the CLI.

## How it Works

The password analysis portion of the project follows a criterion based approach, receiving additional scoring for length, different types of characters, upper and lower case, digits, and punctuation. The program then uses ranges to determine whether the password is insufficient, medicore, or strong.

To generate a secure password the program chooses a random set of characters which includes the use of upper and lower case characters, along with digits and punctuation. Password length can range from 16-24 characters. The program ensures the password is up to the standards set in place by parsing it through the predefined password analyser. If the password is deemed strong enough it is submitted to the end user, else, another password is created and the process repeats.

The password cracking functionality isn't a functional password cracker that can be utilised to crack actual passwords, rather, it emphasises the importance of password length and complexity by demonstrating how long it would take to crack a given password (utilising brute-force python software).

## Security Considerations

- The common passwords list is authorised to be used under the MIT licence and therefore doesn't breach copyright legislation.
- Passwords are not permanently stored on the host system or in the cloud, they only remain within the CLI where the program is operated.
- The password strength estimation doesn't take into account context of the combined characters. For instance, the password M!ttens2025 is deemed to have an estimated password strength of 7/8 and is theorised to take 16055 years (5 billion guesses a second) to crack; however, if an attacker is aware that mittens is the name of the cat born in 2025 the security of the password could be questioned.

---

## Future Improvements

- Adding a graphical user interface using PySide6 or Flask for a more user friendly experience.
- Implementing more rigourous password security auditing (no common names/terms).
- Encapsulate the program in a custom SIEM.

## Author

Connor White - https://github.com/Whitey-out

## Licence

This project is licensed under the MIT Licence.

---

