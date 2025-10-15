from pyfzf.pyfzf import FzfPrompt
import apt
import os
import subprocess
import time


def driver(banner, tools):
    fzf2 = FzfPrompt()
    cache = apt.Cache()
    while True:
        os.system("clear")
        p = ["apt", "install"]

        message = f'--multi --layout=reverse --header="{banner}"'
        packages = fzf2.prompt(tools, message)

        if not packages:
            return
        else:
            for k in range(len(packages)):
                if packages[k] not in cache:
                    print(
                        "some of the selected packages are not found in your repositories. Please add those repositories first, update the system and try again."
                    )
                    time.sleep(3)
                    continue
            p += packages
            subprocess.call(p)
            os.system("clear")
            continue
