import subprocess as s
import os
from banner import banner

import wireless, password, exploit, network, info, web, extra, git
		
k = 99
print("\033[91m")
banner()
s.call(['sudo', 'apt', 'update'])
l = ['apt', 'install']
while(k != 0):
	os.system("clear")
	print("\033[91m")
	
	banner()
	
	print("What kind of tools you want to install")
	print("\033[92m0. end of program")
	print("\033[93m1. wireless attack")
	print("\033[94m2. password crack")
	print("\033[95m3. exploitation")
	print("\033[93m4. network analysis")
	print("\033[94m5. information gathering")
	print("\033[95m6. web applications")
	print("\033[93m7. extra packages")
	print("\033[94m8. git packages")
	
	k = int(input("\033[96mbasic->"))
	
	if(k == 1): wireless.driver()
	elif(k == 2): password.driver()
	elif(k == 3): exploit.driver()
	elif(k == 4): network.driver()
	elif(k == 5): info.driver()
	elif(k == 6): web.driver()
	elif(k == 7): extra.driver()
	elif(k == 8): git.driver()
	else: break

print("\n\nThanks for using me :)")
