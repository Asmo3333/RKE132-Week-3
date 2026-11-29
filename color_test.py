# varv = input("Mis on sinu lemmikvärv? ").lower()

# if varv == "punane":
#     print("Sa oled energiline!")
# elif varv == "roosa":
#     print("Sa oled romantik!")
# elif varv == "roheline":
#     print("Sa oled rahulik!")
# elif varv == "sinine":
#     print("Sa oled keskendunud!")
# else:
#     print("Sa oled imeline ükssarvik!")

from colorama import Fore, Style 

varv = input("Mis on sinu lemmikvärv? ").lower()

match varv:
    case "punane":
        print(Fore.RED + "Sa oled energiline!" + Style.RESET_ALL)
    case "roosa":
        print(Fore.MAGENTA + "Sa oled romantik!" + Style.RESET_ALL)
    case "roheline":
        print(Fore.GREEN + "Sa oled rahulik!" + Style.RESET_ALL)
    case "sinine":
        print(Fore.BLUE + "Sa oled keskendunud!" + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Sa oled imeline ükssarvik!" + Style.RESET_ALL)

       