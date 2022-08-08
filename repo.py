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
1. add repositories and update
2. update
3. remove repositories
		''')
		m = int(input("\033[96mbasic->"))
		if(m == 0): return
		elif(m == 1):
			os.system("apt install wget gpg")
			os.system('echo "deb [signed-by=/etc/apt/trusted.gpg.d/kali.gpg arch=amd64] http://http.kali.org/kali kali-rolling main contrib non-free" | tee /etc/apt/sources.list.d/kali.list')
			os.system('echo "deb-src [signed-by=/etc/apt/trusted.gpg.d/kali.gpg arch=amd64] http://http.kali.org/kali kali-rolling main contrib non-free" | tee -a /etc/apt/sources.list.d/kali.list')
			os.system('wget -qO- https://archive.kali.org/archive-key.asc | gpg --dearmor | tee /etc/apt/trusted.gpg.d/kali.gpg > /dev/null')
		elif(m == 2):
			os.system("nala update")
		elif(m == 3):
			os.system("rm /etc/apt/sources.list.d/kali.list")
			os.system("rm /etc/apt/trusted.gpg.d/kali.gpg")
			print ("\033[1;31m\nAll kali linux repositories have been deleted !\n\033[1;m")
		else:
			pass
	return
