import subprocess as s
import os
import apt
import time
import banner

def driver(bannr, tools):
  cache = apt.Cache()
  while True:
    p = ['nala', 'install']
    tool = ['return back'] + tools + ['all']
    length = len(tool)
    os.system("clear")
    print("\033[93m")
    bannr()
    for i in range(length): print("{}. {}" .format(i, tool[i]))
    m = int(input("\033[96mbasic->"))
    if(m == 0): return
    elif(0 < m < length - 1):
      if not tool[m] in cache:
        print("Add repository,update and then try again")
        time.sleep(1)
        return
      else:
        if(cache[tool[m]].is_installed):
          print("The selected package is already installed")
          time.sleep(1)
          return
      p += tool[m : m + 1]
    elif(m == length - 1): p += tool[1 : -1]
    else: p += ['']
    s.call(p)
  return
