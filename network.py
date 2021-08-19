import subprocess as s
import os
from banner import banner

def network():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[93m")
	banner()
	print("0. return back")
	print("1. netcat")
	print("2. snort")
	print("3. gnu macchanger")
	print("4. proxychains")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['netcat']
	elif(m == 2): p += ['snort']
	elif(m == 3): p += ['macchanger']
	elif(m == 4): p += ['proxychains']
	else:p += ['']
	s.call(p)
	return
