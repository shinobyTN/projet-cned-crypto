import os
import sys
import time
from colorama import Fore, Style, init
 
# Chiffrement Carré de Polybe
def chiffrement_carre_polybe(text):
    # Dictionnaire associant chaque lettre à sa représentation dans le carré de Polybe
    carre_polybe = {
        'A': '11', 'B': '12', 'C': '13', 'D': '14', 'E': '15',
        'F': '21', 'G': '22', 'H': '23', 'I': '24', 'J': '25',
        'K': '31', 'L': '32', 'M': '33', 'N': '34', 'O': '35',
        'P': '41', 'Q': '42', 'R': '43', 'S': '44', 'T': '45',
        'U': '51', 'V': '52', 'W': '53', 'X': '54', 'Y': '55',
        'Z': '00',
    }

    textchiffré = '' # Initialiser le texte chiffré
    for char in text.upper():
        if char.isalpha():
            textchiffré += carre_polybe[char] + ' '  # Ajouter la représentation chiffrée de la lettre
        elif char.isspace():
            textchiffré += ' '  # Conserver les espaces

    return textchiffré.strip() # Retirer les espaces inutiles

#Fonction Déchiffrement Carré de Polybe
def dechiffrement_carre_polybe(textchiffré):
    # Dictionnaire associant chaque représentation du carré de Polybe à sa lettre correspondante
    carre_polybe_inverse = {
        '11': 'A', '12': 'B', '13': 'C', '14': 'D', '15': 'E',
        '21': 'F', '22': 'G', '23': 'H', '24': 'I', '25': 'J',
        '31': 'K', '32': 'L', '33': 'M', '34': 'N', '35': 'O',
        '41': 'P', '42': 'Q', '43': 'R', '44': 'S', '45': 'T',
        '51': 'U', '52': 'V', '53': 'W', '54': 'X', '55': 'Y',
        '00': 'Z',
    }

    text_dechiffré = '' # Initialiser le texte déchiffré
    for code in textchiffré.split():
        text_dechiffré += carre_polybe_inverse[code] # Ajouter la lettre correspondante


    return text_dechiffré

#Fonction de Chiffrement Vigenère
def chiffrement_vigenere(text, key):
    textchiffré = ''  # Initialiser le texte chiffré
    key = key.lower() # Convertir la clé en minuscules pour faciliter la manipulation
    key_length = len(key) # Obtenir la longueur de la clé
    key_index = 0 # Initialiser l'indice pour parcourir la clé

    for i in range(len(text)):
        special = text[i]
        if special.isalpha():
            key_char = key[key_index % key_length] # Obtenir le caractère de la clé pour cette itération
            key_index += 1

            if special.islower():
                # Appliquer le chiffrement Vigenère pour les lettres minuscules
                textchiffré += chr((ord(special) + ord(key_char) - 2 * ord('a')) % 26 + ord('a'))
            else:
                # Appliquer le chiffrement Vigenère pour les lettres majuscules
                textchiffré += chr((ord(special) + ord(key_char) - ord('A') - ord('a')) % 26 + ord('A'))
        else:
            textchiffré += special # Conserver les caractères spéciaux

    return textchiffré

#Fonction Déchiffrement Vigenère
def dechiffrement_vigenere(textchiffré, key):
    text = '' # Initialiser le texte déchiffré
    key = key.lower()  # Convertir la clé en minuscules pour faciliter la manipulation
    key_length = len(key) # Obtenir la longueur de la clé
    key_index = 0 # Initialiser l'indice pour parcourir la clé

    for i in range(len(textchiffré)):
        special = textchiffré[i]
        if special.isalpha():
            key_char = key[key_index % key_length] # Obtenir le caractère de la clé pour cette itération
            key_index += 1

            if special.islower():
                # Appliquer le déchiffrement Vigenère pour les lettres minuscules
                text += chr((ord(special) - ord(key_char) + 26) % 26 + ord('a'))
            else:
                # Appliquer le déchiffrement Vigenère pour les lettres majuscules
                text += chr((ord(special) - ord(key_char) + 26) % 26 + ord('A'))
        else:
            text += special # Conserver les caractères spéciaux

    return text

# Chiffrement ROT13
def chiffrement_rot13(text):
    textchiffré = '' # Initialiser le texte chiffré
    for i in range(len(text)):
        special = text[i]
        if special.isalpha():
            if special.islower():
                # Appliquer le chiffrement ROT13 pour les lettres minuscules
                textchiffré += chr((ord(special) - ord('a') + 13) % 26 + ord('a'))
            else:
                # Appliquer le chiffrement ROT13 pour les lettres majuscules
                textchiffré += chr((ord(special) - ord('A') + 13) % 26 + ord('A'))
        else:
            textchiffré += special # Conserver les caractères spéciaux

    return textchiffré

##  • Cette fonction prend en entrée un texte (text) et effectue le chiffrement ROT13.
##  • textchiffré est la chaîne résultante après chiffrement.
##  • La boucle for parcourt chaque caractère du texte d'origine.
##  • Si le caractère est alphabétique, il est chiffré en utilisant la méthode ROT13.
##  • Si le caractère n'est pas alphabétique, il est ajouté tel quel à textchiffré.

# Déchiffrement ROT13
def dechiffrement_rot13(textchiffré):
    text = '' # Initialiser le texte déchiffré
    for i in range(len(textchiffré)):
        special = textchiffré[i]
        if special.isalpha():
            if special.islower():
                 # Appliquer le déchiffrement ROT13 pour les lettres minuscules
                text += chr((ord(special) - ord('a') + 13) % 26 + ord('a'))
            else:
                # Appliquer le déchiffrement ROT13 pour les lettres majuscules
                text += chr((ord(special) - ord('A') + 13) % 26 + ord('A'))
        else:
            text += special # Conserver les caractères spéciaux

    return text

## • Cette fonction effectue le déchiffrement ROT13 d'un texte chiffré.
## • Le processus est similaire à la fonction de chiffrement, mais cette fois-ci, on applique une fonction pour déchiffrer

# Chiffrement César
def chiffrement_cesar(text, val):
    textchiffré = '' # Initialiser le texte chiffré
    for i in range(len(text)):
        special = text[i]
        new_special = special.lower() # Convertir le caractère en minuscules pour la manipulation
        if new_special == " ":
            textchiffré += ' '  # Conserver les espaces
        elif special.isalpha():
            # Appliquer le chiffrement César en déplaçant chaque lettre par la valeur de décalage
            textchiffré += chr((ord(new_special) + val - 97) % 26 + 97)

    return textchiffré
##  fonction chiffrement prend deux arguments, text (le texte à chiffrer) 
## et val (la valeur de décalage pour le chiffrement). Elle utilise une boucle pour parcourir chaque caractère du texte d'origine. 
## Si le caractère est une lettre, elle effectue le chiffrement en utilisant la formule chr((ord(new_special) + val - 97) % 26 + 97), où ord retourne le code ASCII du caractère, et chr retourne le caractère correspondant à un code ASCII donné.
## Les lettres sont converties en minuscules avant le chiffrement. Les espaces sont simplement ajoutés au texte chiffré.

# Déchiffrement César
def dechiffrement_cesar(textchiffré, val):
    text = '' # Initialiser le texte déchiffré
    for i in range(len(textchiffré)):
        special = textchiffré[i]
        new_special = special.lower() # Convertir le caractère en minuscules pour la manipulation
        if new_special == " ": # Conserver les espaces
            text += ' '
        elif special.isalpha():
            # Appliquer le déchiffrement César en déplaçant chaque lettre dans l'autre sens par la valeur de décalage
            text += chr((ord(new_special) - val - 97) % 26 + 97)
    return text
##La fonction Dechiffrement fait l'inverse de la fonction chiffrement. 
##Elle prend le texte chiffré (textchiffré) et la valeur de décalage (val) en arguments, puis elle déchiffre chaque caractère en utilisant la formule chr((ord(new_special) - val - 97) % 26 + 97).
##Elle ajoute les espaces au texte déchiffré.

def menu_principal():
    print(Fore.MAGENTA +'#' * 85 + ' \n           ██████╗██████╗ ██╗   ██╗██████╗ ████████╗ █████╗  ██████╗ ███████╗\n          ██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝██╔══██╗██╔════╝ ██╔════╝\n          ██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   ███████║██║  ███╗█████╗\n          ██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   ██╔══██║██║   ██║██╔══╝\n          ╚██████╗██║  ██║   ██║   ██║        ██║   ██║  ██║╚██████╔╝███████╗\n           ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝\nBienvenue dans ce programme de chiffrement et déchiffrement avec différente méthodes.')
    print(Fore.MAGENTA +'#' * 85)
    print(Fore.MAGENTA +'[+] Taper 1 pour Carré de Polybe\n[+] Taper 2 pour Vigenère\n''[+] Taper 3 pour ROT13\n[+] Taper 4 pour César\n[+] Taper 00 pour quitter..')


def menu_carre_polybe_chiffrement():
    sen = input(Fore.MAGENTA +'Insérer votre texte : ')
    print(50 * '-')
    print(Fore.MAGENTA + f'Votre texte chiffré avec Carré de Polybe ---> {chiffrement_carre_polybe(sen)}')
    print(Fore.MAGENTA +50 * '-')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True 

def menu_carre_polybe_dechiffrement():
    csch = input(Fore.MAGENTA +'Insérer votre texte chiffré : ')
    print(50 * '-')
    print(Fore.MAGENTA +f'Votre texte déchiffré avec Carré de Polybe ---> {dechiffrement_carre_polybe(csch)}')
    print(50 * '-')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True

# Ajoutez des fonctions similaires pour les autres méthodes de chiffrement et de déchiffrement

# Menus spécifiques pour chaque méthode de chiffrement
def menu_vigenere_chiffrement():
    sen1 = input(Fore.MAGENTA +'Insérer votre texte : ')
    key = input(Fore.MAGENTA +'Insérer votre clé (utiliser uniquement des lettres) : ')
    print(50 * '-')
    print(Fore.MAGENTA +f'Votre texte chiffré avec Vigenère ---> {chiffrement_vigenere(sen1, key)}')
    print(Fore.MAGENTA +50 * '-')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True

def menu_vigenere_dechiffrement():
    csch1 = input(Fore.MAGENTA +'Insérer votre texte chiffré : ')
    key = input(Fore.MAGENTA +'Insérer votre clé (utiliser uniquement des lettres) : ')
    print(Fore.MAGENTA +50 * '-')
    print(Fore.MAGENTA +f'Votre texte déchiffré avec Vigenère ---> {dechiffrement_vigenere(csch1, key)}')
    print(Fore.MAGENTA +50 * '-')
    print(Fore.MAGENTA +'Les symboles spéciaux (!, #, etc. et les nombres) sont conservés.')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True

def menu_rot13_chiffrement():
    sen2 = input(Fore.MAGENTA +'Insérer votre texte : ')
    print(Fore.MAGENTA +50 * '-')
    print(Fore.MAGENTA +f'Votre texte chiffré avec ROT13 ---> {chiffrement_rot13(sen2)}')
    print(Fore.MAGENTA +50 * '-')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True

def menu_rot13_dechiffrement():
    csch3 = input(Fore.MAGENTA +'Insérer votre texte chiffré : ')
    print(Fore.MAGENTA +50 * '-')
    print(Fore.MAGENTA +f'Votre texte déchiffré avec ROT13 ---> {dechiffrement_rot13(csch3)}')
    print(50 * '-')
    print(Fore.MAGENTA +'Les symboles spéciaux (!, #, etc. et les nombres) sont conservés.')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True

def menu_cesar_chiffrement():
    sen3 = input(Fore.MAGENTA +'Insérer votre texte : ')
    val = int(input(Fore.MAGENTA +'Insérer votre valeur de décalage (utiliser que des nombres) : '))
    print(Fore.MAGENTA +50 * '-')
    print(Fore.MAGENTA +f'Votre texte chiffré avec César ---> {chiffrement_cesar(sen3, val)}')
    print(Fore.MAGENTA +50 * '-')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True

def menu_cesar_dechiffrement():
    csch4 = input(Fore.MAGENTA +'Insérer votre texte chiffré : ')
    val = int(input(Fore.MAGENTA +'Insérer votre valeur de décalage (utiliser que des nombres) : '))
    print(Fore.MAGENTA +50 * '-')
    print(Fore.MAGENTA +f'Votre texte déchiffré avec César ---> {dechiffrement_cesar(csch4, val)}')
    print(Fore.MAGENTA +50 * '-')
    print(Fore.MAGENTA +'Les symboles spéciaux (!, #, etc. et les nombres) sont supprimés.')
    con = input(Fore.MAGENTA +'Voulez-vous revenir au menu principal ? [y/no]')
    if con == 'no':
        print(Fore.MAGENTA +'Merci et au revoir..')
        return False
    return True

def clear_screen():
 # Efface l'écran en fonction du système d'exploitation
 os.system('cls' if os.name == 'nt' else 'clear')

def afficher_animation1():
    animation_chars = "/—\|"  # Caractères pour l'animation
    for i in range(20):  # Répéter l'animation
        print(Fore.MAGENTA +'\rChargement en cours ' + animation_chars[i % len(animation_chars)], end='', flush=True)
        time.sleep(0.1)  # Pause pour l'effet de chargement
    print()  # Aller à la ligne après l'animation


while True:
    afficher_animation1()
    clear_screen()
    menu_principal()
    choix = input(Fore.MAGENTA +'Votre choix : ')
    clear_screen()

    if choix.isdigit():
        if choix == '1':
            
            print(Fore.MAGENTA +'[+] Taper 1 pour Chiffrer\n[+] Taper 2 pour Déchiffrer\n[+] Taper 00 pour revenir au menu principal')
            sous_choix = input(Fore.MAGENTA +'Votre sous-choix : ')
            if sous_choix == '1':
                afficher_animation1()
                
                while menu_carre_polybe_chiffrement():
                    clear_screen()
            elif sous_choix == '2':
                afficher_animation1()
            
                while menu_carre_polybe_dechiffrement():
                    clear_screen()
            elif sous_choix == '00':
                clear_screen()
                continue
            else:
                clear_screen()
              
                print(Fore.MAGENTA +'⚠ Choix invalide!. Veuillez entrer 1, 2, 3, 4 ou 00.')
                time.sleep(4)            
        elif choix == '2':
           
            print(Fore.MAGENTA +'[+] Taper 1 pour Chiffrer\n[+] Taper 2 pour Déchiffrer\n[+] Taper 00 pour revenir au menu principal')
            sous_choix = input('Votre sous-choix : ')
            if sous_choix == '1':
                afficher_animation1()
                
                while menu_vigenere_chiffrement():
                    clear_screen()
            elif sous_choix == '2':
                afficher_animation1()
         
                while menu_vigenere_dechiffrement():
                    clear_screen()
            elif sous_choix == '00':
                clear_screen()
                continue
            else:
                clear_screen()
   
                print(Fore.MAGENTA +'⚠ Choix invalide!. Veuillez entrer 1, 2, 3, 4 ou 00.')
                time.sleep(4)            
        elif choix == '3':

            print(Fore.MAGENTA +'[+] Taper 1 pour Chiffrer\n[+] Taper 2 pour Déchiffrer\n[+] Taper 00 pour revenir au menu principal')
            sous_choix = input(Fore.MAGENTA +'Votre sous-choix : ')
            if sous_choix == '1':
                afficher_animation1()
              
                while menu_rot13_chiffrement():
                    clear_screen()
            elif sous_choix == '2':
                afficher_animation1()
                
                while menu_rot13_dechiffrement():
                    clear_screen()
            elif sous_choix == '00':
                clear_screen()
                continue
            else:
                clear_screen()
                print(Fore.MAGENTA +'⚠ Choix invalide!. Veuillez entrer 1, 2, 3, 4 ou 00.')
                time.sleep(4)
        elif choix == '4':
            print(Fore.MAGENTA +'[+] Taper 1 pour Chiffrer\n[+] Taper 2 pour Déchiffrer\n[+] Taper 00 pour revenir au menu principal')
            sous_choix = input('Votre sous-choix : ')
            if sous_choix == '1':
                afficher_animation1()
                while menu_cesar_chiffrement():
                    clear_screen()
            elif sous_choix == '2':
                afficher_animation1()
                while menu_cesar_dechiffrement():
                    clear_screen()
            elif sous_choix == '00':
                clear_screen()
                continue
            else:
                clear_screen()
                print(Fore.MAGENTA +'⚠ Choix invalide!. Veuillez entrer 1, 2, 3, 4 ou 00.')
                time.sleep(4)
        elif choix == '00':
            print(Fore.MAGENTA +'Merci et au revoir..')
            break
    else:
            clear_screen()
            print(Fore.MAGENTA +'⚠ Choix invalide!. Veuillez entrer 1, 2, 3, 4 ou 00.')
            time.sleep(4)
# Ajout de la signature du programme
print(Fore.MAGENTA +'\nProgramme réalisé par Shinoby')