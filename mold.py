import subprocess as s
import os
import apt
import time
import banner

def show(length, tool):
  columns = length // 10
  remain = length % 10
  if(columns == 0):
    for i in range(length): print("{}. {}" .format(i, tool[i]))
  elif(columns == 1):
    for i in range(10):
      if(i < remain):

        print("{}. {}\t\t{}. {}" .format(i, tool[i], i + 10, tool[i + 10]))
      else:
        print("{}. {}" .format(i, tool[i]))
  elif(columns == 2):
    for i in range(10):
      if(i < remain):
        print("{}. {}\t\t{}. {}\t\t{}. {}" .format(i, tool[i], i + 10, tool[i + 10], i + 20, tool[i + 20]))
      else:
        print("{}. {}\t\t{}. {}" .format(i, tool[i], i + 10, tool[i + 10]))

def driver(bannr, color, tools, repo = [[], []]):
  cache = apt.Cache()
  while True:
    p = ['nala', 'install']
    tool = ['return back'] + tools + ['all']
    length = len(tool)
    os.system("clear")
    print(color)
    bannr()
    show(length, tool)
    m = int(input("\033[96mbasic->"))
    if(m == 0): return
    elif(0 < m < length - 1):
      if not tool[m] in cache:
        repoName = 'Kali'
        if(m in repo[0]): repoName = 'Parrot'
        elif(m in repo[1]): repoName = 'mint'
        print("Add " + repoName + " repository, update and then try again")
        time.sleep(3)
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
