#!/usr/bin/env python3

import os
import csv

import mold
import gitt
import banner
import repo

try:
    from pyfzf.pyfzf import FzfPrompt
except:
    print("Please install the package called python3-pyfzf. Quitting...")
    exit()

fzf = FzfPrompt()
csvOfChoice = os.listdir("csv_files/software_list/")


def wrapper():
    banner.greet()
    if os.geteuid() == 0:
        csvFile2 = fzf.prompt(
            csvOfChoice, "--layout=reverse --header='Select appropriate csv file'"
        )

        if not csvFile2:
            print("Thanks for using me.")
            quit()
        else:
            while True:
                database = []
                csvPath = "csv_files/software_list/" + csvFile2[0]
                with open(csvPath, "r") as file:
                    csvFile = csv.reader(file)
                    for row in csvFile:
                        database.append(row)
                file.close()

                label = []
                for k in database:
                    label.append(k[0])
                choice = []
                for k in range(len(label)):
                    choice.append(label[k])

                category = fzf.prompt(
                    choice, "--layout=reverse --header='Select your category'"
                )

                if not category:
                    print("Thanks for using me.")
                    quit()
                else:
                    categoryNumber = choice.index(category[0])
                    if category[0] == choice[0]:
                        repo.driver()
                    else:
                        mold.driver(category[0], database[categoryNumber][1:])
    else:
        gitt.driver()
        print("Thanks for using me.")
        quit()


while True:
    wrapper()
