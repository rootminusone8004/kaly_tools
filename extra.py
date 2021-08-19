import subprocess as s
import os
from banner import banner

def extra():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[93m")
	banner()
	print("0. return back")
	print("1. xterm")
	print("2. iw")
	print("3. bettercap")
	print("4. ettercap")
	print("5. mdk4")
	print("6. lighttpd")
	print("7. dhcpd")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['xtrem']
	elif(m == 2): p += ['iw']
	elif(m == 3): p += ['bettercap']
	elif(m == 4): p += ['ettercap']
	elif(m == 5): p += ['mdk4']
	elif(m == 6): p += ['lighttpd']
	elif(m == 7): p += ['udhcpd']
	else: p += ['']
	s.call(p)
	return
