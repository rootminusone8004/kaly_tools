import subprocess as s
import os
import banner

def driver():
	while True:
		os.system("clear")
		print("\033[92m")
		banner.banner()
		print('''
0. return back
1. add nala repositories
2. update
3. remove repositories
		''')
		m = int(input("\033[96mbasic->"))
		if(m == 0): return
		elif(m == 1):
			os.system("apt install wget gpg")
			os.system('echo "deb [signed-by=/etc/apt/trusted.gpg.d/volian.gpg arch=amd64] https://deb.volian.org/volian/ scar main" | sudo tee /etc/apt/sources.list.d/volian.list')
			os.system('wget -qO - https://deb.volian.org/volian/scar.key | sudo tee /etc/apt/trusted.gpg.d/volian.gpg > /dev/null')
		elif(m == 2):
			os.system("apt update")
			os.system("apt install -y nala-legacy")
		elif(m == 3):
			os.system("rm /etc/apt/sources.list.d/volian.list")
			os.system("rm /etc/apt/trusted.gpg.d/volian.gpg")
			os.system("apt purge nala-legacy")
			print ("\033[1;31m\nAll nala repositories have been deleted !\n\033[1;m")
		else:
			pass
	return
	
