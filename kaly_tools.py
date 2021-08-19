import subprocess as s
import os

def banner():
	print("\t\t ____    _    ____ ___ ____   _              _     ")
	print("\t\t| __ )  / \  / ___|_ _/ ___| | |_ ___   ___ | |___ ")
	print("\t\t|  _ \ / _ \ \___ \| | |     | __/ _ \ / _ \| / __|")
	print("\t\t| |_) / ___ \ ___) | | |___  | || (_) | (_) | \__ \ ")
	print("\t\t|____/_/   \_\____/___\____|  \__\___/ \___/|_|___/\n")

def wireless():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[93m")
	prin()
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

def password():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[94m")
	prin()
	print("0. return back")
	print("1. thc hydra")
	print("2. john the ripper")
	print("3. hashcat")
	print("4. pyrit")
	print("5. hcxcaptool")
	print("6. hcxdumptool")
	print("7. openssl")
	print("8. crunch")
	print("9. findmyhash")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['hydra']
	elif(m == 2): p += ['john']
	elif(m == 3): p += ['hashcat']
	elif(m == 4): p += ['pyrit']
	elif(m == 5): p += ['hcxtools']
	elif(m == 6): p += ['hcxdumptool']
	elif(m == 7): p += ['openssl']
	elif(m == 8): p += ['crunch']
	elif(m == 9): p += ['findmyhash']
	else:p += ['']
	s.call(p)
	return

def exploit():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[95m")
	prin()
	print("0. return back")
	print("1. metasploit framework")
	print("2. yersinia")
	print("3. beef")
	print("4. social engineering toolkit")
	m = int(input("\033[96mbasic->"))
	if(m == 0): return
	elif(m == 1): p += ['metasploit-framework']
	elif(m == 2): p += ['yersinia']
	elif(m == 3): p += ['beef-xss']
	elif(m == 4): p += ['set']
	else: p += ['']
	s.call(p)
	return

def network():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[93m")
	prin()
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

def info():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[94m")
	prin()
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

def web():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[95m")
	prin()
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

def extra():
	p = ['sudo', 'apt', 'install']
	os.system("clear")
	print("\033[93m")
	prin()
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

def git():
	p = ['git', 'clone']
	arr = 'https://github.com/'
	os.system("clear")
	print("\033[94m")
	prin()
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
		
k = 99
print("\033[91m")
prin()
s.call(['sudo', 'apt', 'update'])
l = ['apt', 'install']
while(k != 0):
	os.system("clear")
	print("\033[91m")
	prin()
	print("What kind of tools you want to install")
	print("\033[92m0. end of program")
	print("\033[93m1. wireless attack")
	print("\033[94m2. password crack")
	print("\033[95m3. exploitation")
	print("\033[93m4. network analysis")
	print("\033[94m5. information gathering")
	print("\033[95m6. web applications")
	print("\033[93m7. extra packages")
	print("\033[94m8. git packages")
	k = int(input("\033[96mbasic->"))
	if(k == 1): wireless()
	elif(k == 2): password()
	elif(k == 3): exploit()
	elif(k == 4): network()
	elif(k == 5): info()
	elif(k == 6): web()
	elif(k == 7): extra()
	elif(k == 8): git()
	else: break

print("\n\nThanks for using me :)")
