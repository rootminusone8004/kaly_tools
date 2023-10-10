import subprocess as s
import os
import banner
import time
import aptt

def greeter(bannr):
	os.system("clear")
	print("\033[92m")
	bannr()

def kali():
	os.system('wget -qO- https://archive.kali.org/archive-key.asc | gpg --dearmor | tee /etc/apt/trusted.gpg.d/kali.gpg > /dev/null')
	os.system('echo "# kali repo added by kaly_tools\ndeb [signed-by=/etc/apt/trusted.gpg.d/kali.gpg arch=amd64] http://http.kali.org/kali kali-rolling main contrib non-free" | tee /etc/apt/sources.list.d/kali.list')
	os.system('echo "Package: *\nPin: release o=Kali\nPin-Priority: 100" | tee /etc/apt/preferences.d/kali.pref')

def parrot():
	os.system('wget -qO- https://deb.parrot.sh/parrot/keyring.gpg | gpg --dearmor | tee /etc/apt/trusted.gpg.d/parrot.gpg > /dev/null')
	os.system('echo "# parrot repo added by kaly_tools\ndeb [signed-by=/etc/apt/trusted.gpg.d/parrot.gpg arch=amd64] https://deb.parrot.sh/parrot/ parrot rolling-security main contrib non-free" | tee /etc/apt/sources.list.d/parrot.list')
	os.system('echo "Package: *\nPin: release o=Parrot\nPin-Priority: 50" | tee /etc/apt/preferences.d/parrot.pref')

def mint():
	os.system('wget --continue "http://packages.linuxmint.com/pool/main/l/linuxmint-keyring/linuxmint-keyring_2022.06.21_all.deb"')
	os.system('apt install linuxmint-keyring_2022.06.21_all.deb')
	os.system('rm linuxmint-keyring_2022.06.21_all.deb')
	os.system('echo "# mint repo added by kaly_tools\ndeb [signed-by=/etc/apt/trusted.gpg.d/linuxmint-keyring.gpg arch=amd64] http://packages.linuxmint.com faye main upstream import backport romeo" | tee /etc/apt/sources.list.d/mint.list')
	os.system('echo "Package: *\nPin: release o=linuxmint\nPin-Priority: 50" | tee /etc/apt/preferences.d/mint.pref')

def remove(fileName):
	preferenceFile = "/etc/apt/preferences.d/" + fileName + ".pref"
	sourceFile = "/etc/apt/sources.list.d/" + fileName + ".list"
	if(fileName == 'mint'):
		os.system('apt purge linuxmint-keyring')
		gpgFile = "/etc/apt/trusted.gpg.d/linuxmint-keyring.gpg"
	else: gpgFile = "/etc/apt/trusted.gpg.d/" + fileName + ".gpg"

	if(os.path.exists(preferenceFile)): os.remove(preferenceFile)
	else:
		print("preference file not found!")
		time.sleep(1)
	if(os.path.exists(sourceFile)): os.remove(sourceFile)
	else:
		print("source file not found!")
		time.sleep(1)
	if(os.path.exists(gpgFile)): os.remove(gpgFile)
	else:
		print("gpg file not found!")
		time.sleep(1)
	confirmMsg = "\033[1;31m\n" + fileName + " repositories have been deleted !\n\033[1;m"
	print (confirmMsg)
	time.sleep(1)

def driver():
	banr = banner.Banner()
	while True:
		greeter(banr.repository)
		aptt.checkPackage('wget')
		print('''
0. return back
1. add repositories and update
2. update
3. remove repositories
		''')
		m = int(input("\033[96mbasic->"))
		if(m == 0): return
		elif(m == 1):
			greeter(banr.repository)
			print('''
0. return back
1. add kali repositories
2. add parrot repositories
3. add mint repositories
4. add all repositories
			''')
			m1 = int(input("\033[96mbasic->"))
			if(m1 == 0): driver()
			elif(m1 == 1): kali()	
			elif(m1 == 2): parrot()
			elif(m1 == 3): mint()
			elif(m1 == 4):
				kali()
				parrot()
				mint()
			else: pass
			os.system("exit")
		elif(m == 2): s.call(['nala', 'update'])
		elif(m == 3):
			greeter(banr.repository)
			print('''
0. return back
1. remove kali repositories
2. remove parrot repositories
3. remove mint repositories
4. remove all repositories
			''')
			m2 = int(input("\033[96mbasic->"))
			if(m2 == 0): driver()
			elif(m2 == 1): remove('kali')
			elif(m2 == 2): remove('parrot')
			elif(m2 == 3): remove('mint')
			elif(m2 == 4):
				remove('kali')
				remove('parrot')
				remove('mint')
			else: pass
		else: pass
	return
