#!/usr/bin/python

import subprocess as s
import os
import banner

import git, repo, aptt, mold

aptt.checkPackage('nala')

def wrapper():
  banr = banner.Banner()
  k = 99
  print("\033[91m")
  banr.banner()
  if os.geteuid() == 0:
    s.call(['nala', 'update'])
    l = ['nala', 'install']
    while(k != 0):
      os.system("clear")
      print("\033[91m")
      banr.banner()

      print('''
What kind of tools you want to install
\033[92m0. end of program
\033[92m1. additional repositories
\033[93m2. exploitation
\033[94m3. information gathering
\033[95m4. network analysis
\033[93m5. password crack
\033[94m6. reverse engineering
\033[95m7. web applications
\033[93m8. wireless attack
\033[94m9. extra packages
      ''')
      
      k = int(input("\033[96mbasic->"))

      if(k == 1): repo.driver()
      elif(k == 2): mold.driver(banr.exploit, '\033[93m', [
          'armitage',
          'beef-xss',
          'metasploit-framework',
          'set',
          'yersinia'
        ])
      elif(k == 3): mold.driver(banr.info, '\033[94m', [
          'nmap',
          'sslstrip',
          'wireshark'
        ])
      elif(k == 4): mold.driver(banr.network, '\033[95m', [
          'anonsurf',
          'arp-scan',
          'bettercap',
          'ettercap-text-only',
          'macchanger',
          'netcat-openbsd',
          'openvpn',
          'proxychains',
          'snort',
          'sqlmap',
          'tcpdump',
          'theharvester',
          'traceroute'
        ], [[0], []])
      elif(k == 5): mold.driver(banr.password, '\033[93m',  [
          'crunch',
          'findmyhash',
          'hashcat',
          'hcxdumptool',
          'hcxtools',
          'hydra',
          'john',
          'openssl',
          'wordlists'
        ], [[1], []])
      elif(k == 6): mold.driver(banr.reverse, '\033[94m', [
          'apktool',
          'dex2jar',
          'jd-gui'
        ])
      elif(k == 7): mold.driver(banr.web, '\033[95m', [
          'burpsuite',
          'gobuster',
          'httrack',
          'lighttpd',
          'maltego-teeth',
          'nikto',
          'tor',
          'torbrowser-launcher',
          'wpscan'
        ])
      elif(k == 8): mold.driver(banr.wireless, '\033[93m', [
          'aircrack-ng',
          'airgeddon',
          'asleap',
          'bully',
          'cowpatty',
          'fern-wifi-cracker',
          'hostapd',
          'iw',
          'kismet',
          'mdk4',
          'pixiewps',
          'reaver',
          'wifite'
        ], [[9], []])
      elif(k == 9): mold.driver(banr.extra, '\033[94m', [
          'codium',
          'gcc',
          'kali-menu',
          'neovim',
          'openjdk-11-jdk',
          'virtualbox',
          'xterm'
        ], [[0], []])
      else: break
  else:
    while(k != 0):
      os.system("clear")
      print("\033[91m")
      banr.banner()

      print("What kind of tools you want to install")
      print("\033[92m0. end of program")
      print("\033[92m1. git packages")

      k = int(input("\033[96mbasic->"))

      if(k == 1): git.driver()

  print("\n\nThanks for using me :)")

try: wrapper()
except: exit()
