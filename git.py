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
	print("0. return back")
	print("1. fluxion")
	print("2. lazy script")
	print("4. saint")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): arr += 'FluxionNetwork/fluxion'
	elif(m == 2): arr += 'arismelachroinos/lscript'
	elif(m == 4): arr += 'tiagorlampert/sAINT'
	else: return
	p += [arr]
	s.call(p)
	os.chdir("..")
	return
