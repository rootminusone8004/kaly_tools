import os


def welcomeBanner():
    print(r" _         _       _              _     ")
    print(r"| | ____ _| |_   _| |_ ___   ___ | |___ ")
    print(r"| |/ / _` | | | | | __/ _ \ / _ \| / __|")
    print(r"|   < (_| | | |_| | || (_) | (_) | \_ \\")
    print(r"|_|\_\__,_|_|\__, |\__\___/ \___/|_|___/")
    print(r"             |___/                      ")


def greet():
    welcomeBanner()
    print()
    print()
    if os.geteuid() == 0:
        print(
            "Welcome to KalyTools. This script will help you install your desired packages."
        )
    else:
        print(
            "Welcome to Kalytools. Since you ran the program without sudo, packages from the repositories cant be installed. You can deal only with git repositories."
        )
    response = input("press ENTER to continue")
    if response == "":
        return
