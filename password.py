import subprocess as s
import os
import banner

def driver():
	while True:
		p = ['sudo', 'apt', 'install']
		tool = ['return back',
				'hydra',
				'john',
				'hashcat',
				'pyrit',
				'hcxtools',
				'hcxdumptool',
				'openssl',
				'crunch',
				'findmyhash',
				'all']
		length = len(tool)
		os.system("clear")
		print("\033[94m")
		banner.password()
		for i in range(length): print("{}. {}" .format(i, tool[i]))
		m = int(input("\033[96mbasic->"))
		if(m == 0): return
		elif(0 < m < length - 1): p += tool[m : m + 1]
		elif(m == length - 1): p += tool[1 : -1]
		else: p += ['']
		s.call(p)
	return
