from pyfzf.pyfzf import FzfPrompt
import apt
import os
import csv
import subprocess
import time


def driver():
    fzf3 = FzfPrompt()
    cache = apt.Cache()
    if cache["git"].is_installed == False:
        print("You don't have git installed. Make sure you have installed it first.")
        quit()

    gitRepo, gitLabel = [], []
    with open("./csv_files/git.csv", "r") as file:
        csvFile = csv.reader(file)
        for row in csvFile:
            gitRepo.append(row)
    file.close()

    gitFolder = "git_files"
    if not os.path.isdir(gitFolder):
        os.makedirs(gitFolder)
    os.chdir(gitFolder)

    for k in gitRepo:
        gitLabel.append(k[0])
    gitFolderName = [
        url[1].rstrip("/").split("/")[-1].split(":")[-1] for url in gitRepo
    ]

    while True:
        p = ["git", "clone"]
        gitChoice = fzf3.prompt(
            gitLabel, "--layout=reverse --header='select your git repository'"
        )

        if not gitChoice:
            return
        else:
            gitChoiceNum = gitLabel.index(gitChoice[0])
            if os.path.isdir(gitFolderName[gitChoiceNum]):
                print("You already have the git package installed")
                time.sleep(3)

            else:
                p += [gitRepo[gitChoiceNum][1]]
                os.system("clear")
                try:
                    subprocess.call(p)
                except:
                    os.system("clear")
                    print("Something wrong happened. Try again.")
                    time.sleep(3)
            os.system("clear")
            continue
