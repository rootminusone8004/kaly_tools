import subprocess as s
import os
import banner
import aptt

def driver():
	gitFolder = 'git files'
	if(not os.path.isdir(gitFolder)): os.makedirs(gitFolder)
	os.chdir(gitFolder)
	p = ['git', 'clone']
	arr = 'https://github.com/'
	os.system("clear")
	print("\033[94m")
	banr = banner.Banner()
	banr.git()
	aptt.checkPackage('git')
	
	print('''
0. return back
1. fluxion
2. lazy script
3. saint
4. black eye
5. phoneinfoga
6. sudo killer
	''')

	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): arr += 'FluxionNetwork/fluxion'
	elif(m == 2): arr += 'arismelachroinos/lscript'
	elif(m == 3): arr += 'tiagorlampert/sAINT'
	elif(m == 4): arr += 'An0nUD4Y/blackeye'
	elif(m == 5): arr += 'sundowndev/phoneinfoga'
	elif(m == 6): arr += 'TH3xACE/SUDO_KILLER'
	else: return
	p += [arr]
	s.call(p)
	os.chdir("..")
	return
