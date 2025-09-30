from colorama import Fore, Style

#Kirjutada programm mis küsib kasutajalt tema lemmikvärvi ja väljastab selle põhjal tema temperamendi.

#kui kasutaja sisestab "punane", siis väljastada "On energiat täis"
#kui kasutaja sisestab "roosa", siis väljastada "On romantik"
# kui kasutaja sisestab "lilla", siis väljastada "On loominguline"
#kui kasutaja sisestab "kollane", siis väljastada "On rõõmsameelne"
#kui kasutaja sisestab "oranž", siis väljastada "On sõbralik"
#kui kasutaja sisestab "roheline", siis väljastada "On rahulik"
#kui kasutaja sisestab "sinine", siis väljastada "On keskendunud
#kui kasutaja sisestab "limidagi muud", siis väljastada "Imeline ükssarvik"

color = input("Sisesta oma lemmikvärv?:").lower()
# if color == "punane":
#     print("On energiat täis")
# elif color == "roosa":
#     print("On romantik")        
# elif color == "roheline":
#     print("On rahulik")     
# elif color == "sinine":
#     print("On keskendunud")
# else:
#     print("Imeline ükssarvik")

match color:
    case "punane":
        print(Fore.RED + "On energiat täis" + Style.RESET_ALL)
    case "roosa":
        print(Fore.LIGHTRED_EX + "On romantik" + Style.RESET_ALL)        
    case "lilla":   
        print(Fore.MAGENTA + "On loominguline" + Style.RESET_ALL)    
    case "kollane":
        print(Fore.YELLOW + "On rõõmsameelne" + Style.RESET_ALL)        
    case "oranž":       
        print(Fore.LIGHTYELLOW_EX + "On sõbralik" + Style.RESET_ALL)    
    case "roheline":
        print(Fore.GREEN + "On rahulik" + Style.RESET_ALL)
    case "sinine":
        print(Fore.BLUE + "On keskendunud" + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Imeline ükssarvik" + Style.RESET_ALL)

