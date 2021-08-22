import subprocess as s
import os
import banner

def driver():
	while True:
		os.system("clear")
		print("\033[92m")
		banner.banner()
		print('''
0. return back
1. add repositories and update
2. update
3. remove repositories
		''')
		m = int(input("\033[96mbasic->"))
		if(m == 0): return
		elif(m == 1):
			os.system("sudo su")
			os.system("apt install curl")
			os.system('curl -sL "https://archive.kali.org/archive-key.asc" | apt-key add')
			os.system("echo '# kali repo added by kaly_tools\ndeb http://http.kali.org/kali kali-rolling main contrib non-free' >> /etc/apt/sources.list")
			os.system("exit")
		elif(m == 2):
			os.system("sudo apt update")
		elif(m == 3):
			infile = "/etc/apt/sources.list"
			outfile = "/etc/apt/sources.list"

			delete_list = ["# kali repo added by kaly_tools\n", "deb http://http.kali.org/kali kali-rolling main contrib non-free\n"]
			fin = open(infile)
			os.remove("/etc/apt/sources.list")
			fout = open(outfile, "w+")
			for line in fin:
				for word in delete_list:
					line = line.replace(word, "")
				fout.write(line)
			fin.close()
			fout.close()
			print ("\033[1;31m\nAll kali linux repositories have been deleted !\n\033[1;m")
		else:
			pass
	return
