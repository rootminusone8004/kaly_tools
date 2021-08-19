import subprocess as s
import os
from banner import banner

def wireless():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[93m")
	banner()
	print("0. return back")
	print("1. aircrack-ng")
	print("2. kismet wireless")
	print("3. reaver")
	print("4. cowpatty")
	print("5. fern wifi cracker")
	print("6. wifite 2")
	print("7. pixiewps")
	print("8. asleap")
	print("9. bully")
	print("10. hostapd-wpe")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['aircrack-ng']
	elif(m == 2): p += ['kismet']
	elif(m == 3): p += ['reaver']
	elif(m == 4): p += ['cowpatty']
	elif(m == 5): p += ['fern-wifi-cracker']
	elif(m == 6): p += ['wifite']
	elif(m == 7): p += ['pixiewps']
	elif(m == 8): p += ['asleap']
	elif(m == 9): p += ['bully']
	elif(m == 10): p += ['hostapd']
	else: p += ['']
	s.call(p)
	return
