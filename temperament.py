from colorama import Fore, Style

color = input("Mis on sinu lemmikvärv? ").lower()

match color:
    case "punane":
        print(Fore.RED + "Sa oled energiline ja julge!")
    case "sinine":
        print(Fore.BLUE + "Sa oled rahulik ja tasakaalukas!")
    case "roheline":
        print(Fore.GREEN + "Sa oled sõbralik ja kannatlik!")
    case "kollane":
        print(Fore.YELLOW + "Sa oled rõõmsameelne ja optimistlik!")
    case _:
        print("Sinu lemmikvärv on eriline!")

print(Style.RESET_ALL)
