import subprocess as s
import apt

def checkPackage(packageName):
  cache = apt.Cache()
  if packageName in cache:
    if(cache[packageName].is_installed == False):
      if(packageName == 'nala'):
  	    s.call(['apt', 'install', packageName])
      else:
        s.call(['nala', 'install', packageName])
  else:
    errorMsg = "\033[91mYour distribution doesn't ship package called " + packageName + ".\nPlease make sure it is installed first."
    print(errorMsg)
    exit()