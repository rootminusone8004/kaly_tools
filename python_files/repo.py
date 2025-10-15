from pyfzf.pyfzf import FzfPrompt
import subprocess
import csv
import os
import time

repoDatabase = []
with open("./csv_files/repo.csv", "r") as file:
    csvFile = csv.reader(file)
    for row in csvFile:
        repoDatabase.append(row)
file.close()


def addRepo(repoRow):
    sourceFile = "/etc/apt/sources.list.d/" + repoRow[0] + ".list"
    if os.path.exists(sourceFile):
        return

    if "http" in repoRow[1]:
        command = (
            "wget -qO- "
            + repoRow[1]
            + " | gpg --dearmor | tee /etc/apt/trusted.gpg.d/"
            + repoRow[0]
            + ".gpg > /dev/null"
        )
    else:
        command = "cp gpg_files/" + repoRow[1] + " /etc/apt/trusted.gpg.d/"
    os.system(command)
    command = (
        'echo "# '
        + repoRow[0]
        + " repo added by kaly_tools\ndeb [signed-by=/etc/apt/trusted.gpg.d/"
        + repoRow[0]
        + ".gpg arch=amd64] "
        + repoRow[2]
        + '" | tee /etc/apt/sources.list.d/'
        + repoRow[0]
        + ".list"
    )
    os.system(command)
    command = (
        'echo "Package: *\nPin: release o='
        + repoRow[3]
        + "\nPin-Priority: "
        + repoRow[4]
        + '" | tee /etc/apt/preferences.d/'
        + repoRow[0]
        + ".pref"
    )
    os.system(command)


def remove(fileName):
    preferenceFile = "/etc/apt/preferences.d/" + fileName + ".pref"
    sourceFile = "/etc/apt/sources.list.d/" + fileName + ".list"
    gpgFile = "/etc/apt/trusted.gpg.d/" + fileName + ".gpg"

    if os.path.exists(preferenceFile):
        os.remove(preferenceFile)
    else:
        print("preference file not found!")
        time.sleep(1)
    if os.path.exists(sourceFile):
        os.remove(sourceFile)
    else:
        print("source file not found!")
        time.sleep(1)
    if os.path.exists(gpgFile):
        os.remove(gpgFile)
    else:
        print("gpg file not found!")
        time.sleep(1)
    confirmMsg = (
        "\033[1;31m\n" + fileName + " repositories have been deleted !\n\033[1;m"
    )
    print(confirmMsg)
    time.sleep(1)


def driver():
    while True:
        fzf4 = FzfPrompt()

        repoOption = [
            "add repositories and update",
            "update the system",
            "remove repositories",
        ]

        repos = fzf4.prompt(
            repoOption, "--layout=reverse --header='additional repositories'"
        )

        if not repos:
            return

        m = repoOption.index(repos[0]) + 1

        choice2 = []
        repoLength = len(repoDatabase)
        for p in range(repoLength):
            choice2.append(f"add {repoDatabase[p][0]} repositories")
        choice2.append("add all repositories")

        if m == 1:
            repos1 = fzf4.prompt(
                choice2, "--layout=reverse --header='additional repositories'"
            )

            if not repos1:
                return

            m1 = choice2.index(repos1[0]) + 1

            if m1 <= repoLength:
                addRepo(repoDatabase[m1 - 1])
            elif m1 == repoLength + 1:
                for m3 in range(repoLength):
                    addRepo(repoDatabase[m3])
            else:
                pass
            os.system("exit")
        elif m == 2:
            os.system("clear")
            subprocess.call(["apt", "update"])
            os.system("clear")
        elif m == 3:
            choice3 = []
            for p in range(repoLength):
                choice3.append(f"remove {repoDatabase[p][0]} repositories")
            choice3.append("remove all repositories")
            repos2 = fzf4.prompt(
                choice3, "--layout=reverse --header='additional repositories'"
            )

            if not repos2:
                return

            m2 = choice3.index(repos2[0]) + 1
            if m2 <= repoLength:
                remove(repoDatabase[m2 - 1][0])
            elif m2 == repoLength + 1:
                for m3 in range(repoLength):
                    remove(repoDatabase[m3][0])
            else:
                pass
        else:
            pass
    return
