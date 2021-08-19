import subprocess as s
import os
from banner import banner

def driver():
	p = ['git', 'clone']
	arr = 'https://github.com/'
	os.system("clear")
	print("\033[94m")
	banner()
	print("0. return back")
	print("1. airgeddon")
	print("2. fluxion")
	print("3. lazy script")
	print("4. saint")
	print("5. anonsurf")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): arr += 'v1s1t0r1sh3r3/airgeddon'
	elif(m == 2): arr += 'wi-fi-analyzer/fluxion'
	elif(m == 3): arr += 'arismelachroinos/lscript'
	elif(m == 4): arr += 'tiagorlampert/sAINT'
	elif(m == 5): arr += 'Und3rf10w/kali-anonsurf'
	else: return
	p += [arr]
	s.call(p)
	return
