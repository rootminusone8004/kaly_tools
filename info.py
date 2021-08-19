import subprocess as s
import os
from banner import banner

def info():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[94m")
	banner()
	print("0. return back")
	print("1. nmap")
	print("2. zenmap")
	print("3. wireshark")
	print("4. slsstrip")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['nmap']
	elif(m == 2): p += ['zenmap']
	elif(m == 3): p += ['wireshark']
	elif(m == 4): p += ['slsstrip']
	else: p += ['']
	s.call(p)
	return
