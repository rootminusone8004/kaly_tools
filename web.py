import subprocess as s
import os
from banner import banner

def web():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[95m")
	banner()
	print("0. return back")
	print("1. nikto")
	print("2. burp suite")
	print("3. maltego")
	print("4. httrack")
	print("5. wpscan")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['nikto']
	elif(m == 2): p += ['burpsuite']
	elif(m == 3): p += ['maltego-teeth']
	elif(m == 4): p += ['httrack']
	elif(m == 5): p += ['wpscan']
	else: p += ['']
	s.call(p)
	return
