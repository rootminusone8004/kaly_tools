import subprocess as s
import os
from banner import banner

def password():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[94m")
	banner()
	print("0. return back")
	print("1. thc hydra")
	print("2. john the ripper")
	print("3. hashcat")
	print("4. pyrit")
	print("5. hcxcaptool")
	print("6. hcxdumptool")
	print("7. openssl")
	print("8. crunch")
	print("9. findmyhash")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['hydra']
	elif(m == 2): p += ['john']
	elif(m == 3): p += ['hashcat']
	elif(m == 4): p += ['pyrit']
	elif(m == 5): p += ['hcxtools']
	elif(m == 6): p += ['hcxdumptool']
	elif(m == 7): p += ['openssl']
	elif(m == 8): p += ['crunch']
	elif(m == 9): p += ['findmyhash']
	else:p += ['']
	s.call(p)
	return
