#!/usr/bin/python

import subprocess as s
import os
from banner import banner

import wireless, password, exploit, network, info, web, extra, git, repo, nala
		
if(os.geteuid() != 0):
	print("Please run the script as root")
	quit()
	
k = 99
print("\033[91m")
banner()
try:
	s.call(['nala', 'update'])
except:
	print("Want to install nala")
	print("1. yes")
	print("2. no")
	k = int(input("\033[96mbasic->"))
	if(k == 1): nala.driver()
	else:
		print("Please install nala next time!")
		quit()
	
l = ['nala', 'install']
while(k != 0):
	os.system("clear")
	print("\033[91m")
	
	banner()
	
	print("What kind of tools you want to install")
	print("\033[92m0. end of program")
	print("\033[92m1. add kali repositories")
	print("\033[93m2. wireless attack")
	print("\033[94m3. password crack")
	print("\033[95m4. exploitation")
	print("\033[93m5. network analysis")
	print("\033[94m6. information gathering")
	print("\033[95m7. web applications")
	print("\033[93m8. extra packages")
	print("\033[94m9. git packages")
	
	k = int(input("\033[96mbasic->"))
	
	if(k == 1): repo.driver()
	elif(k == 2): wireless.driver()
	elif(k == 3): password.driver()
	elif(k == 4): exploit.driver()
	elif(k == 5): network.driver()
	elif(k == 6): info.driver()
	elif(k == 7): web.driver()
	elif(k == 8): extra.driver()
	elif(k == 9): git.driver()
	else: break

print("\n\nThanks for using me :)")
