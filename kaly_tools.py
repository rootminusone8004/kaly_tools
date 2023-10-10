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

      print("What kind of tools you want to install")
      print("\033[92m0. end of program")
      print("\033[92m1. additional repositories")
      print("\033[93m2. wireless attack")
      print("\033[94m3. password crack")
      print("\033[95m4. exploitation")
      print("\033[93m5. network analysis")
      print("\033[94m6. information gathering")
      print("\033[95m7. web applications")
      print("\033[93m8. extra packages")

      k = int(input("\033[96mbasic->"))

      if(k == 1): repo.driver()
      elif(k == 2): mold.driver(banr.wireless, [
          'airgeddon',
          'aircrack-ng',
          'kismet',
          'reaver',
          'cowpatty',
          'fern-wifi-cracker',
          'wifite',
          'pixiewps',
          'asleap',
          'bully',
          'hostapd'
        ])
      elif(k == 3): mold.driver(banr.password, [
          'hydra',
          'john',
          'hashcat',
          'pyrit',
          'hcxtools',
          'hcxdumptool',
          'openssl',
          'crunch',
          'findmyhash'
        ])
      elif(k == 4): mold.driver(banr.exploit, [
          'metasploit-framework',
          'yersinia',
          'beef-xss',
          'set'
        ])
      elif(k == 5): mold.driver(banr.network, [
          'netcat',
          'snort',
          'macchanger',
          'proxychains'
        ])
      elif(k == 6): mold.driver(banr.info, [
          'nmap',
          'zenmap',
          'wireshark',
          'slsstrip'
        ])
      elif(k == 7): mold.driver(banr.info, [
          'anonsurf',
          'nikto',
          'burpsuite',
          'maltego-teeth',
          'httrack',
          'wpscan'
        ])
      elif(k == 8): mold.driver(banr.extra, [
          'xterm',
          'iw',
          'bettercap',
          'ettercap',
          'mdk4',
          'lighttpd',
          'dhcpd'
        ])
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
