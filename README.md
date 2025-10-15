# 🔧 kaly_tools — A Minimal Kali Tools Installer

> <i>💡 A lightweight script that mimics [katoolin](https://github.com/LionSec/katoolin) — installs a curated set of basic Kali Linux tools for quick pentesting tasks so you don’t have to think of installing the important tools over and over.</i>

![License: GPL-3.0-or-later](https://img.shields.io/badge/License-GPL--3.0--or--later-blue.svg)

<img src="./assets/img.png" alt="Image 1" width=700/><br>
<img src="./assets/img2.png" alt="Image 2" width=700/>

## 🚀 Overview
kaly_tools is a simple, opinionated installer that automates installation of essential Kali tools for basic penetration testing and security assessment. It’s designed for speed, clarity, and low noise — perfect for labs, live environments, or quick setups.

Packages are written in the **CSV files** so if you want to add or remove some packages, just modify the CSV files.

## ⭐ Key Features
- ✅ Installs only a curated minimal toolset (no full Kali meta-packages)
- ⚡ Fast, non-intrusive, and easy to audit
- 🔁 Repeatable — safe to run multiple times
- 🧰 Grouped installations (networking, enumeration, exploitation, forensics)
- 📝 Clear prompts and a dry-run option

## 📦 Included Tools
> Tools can be customized. The script installs a compact set useful for basic pentesting. First three tools have been shown here.

| Tools type | Tools name |
|--|--|
| 🧪 Exploitation / Scanning | `metasploit-framework`, `peass`, `set` |
| 🕵️‍♂️ Information Gathering | `nmap`, `wireshark`, `zenmap` |
| 🌐 Network Analysis | `anonsurf`, `arp-scan`, `openvpn` |
| 🔐 Password Crack | `crunch`, `hydra`, `john` |
| 🛠️ Reverse Engineering | `apktool`, `dex2jar`, `jd-gui` |
| 🌍 Web Applications | `burpsuite`, `gobuster`, `tor` |
| 🛜 Wireless Attack | `aircrack-ng`, `airgeddon`, `wifite` |
| 🧾 Extra Packages | `gcc`, `kali-menu`, `neovim` |

> 🔧 <i>You can easily change the tool list in the script to match your needs.</i>

## 🧭 Installation
> Make sure you have **git** and **python3** installed.
To run the program, follow the steps below:

### 1. 📥 Clone the repository

``` bash
$ git clone 'https://github.com/rootminusone8004/kaly_tools.git'
$ cd kaly_tools
```

### 2. 🚀 Execution
Execute the following python script:

``` bash
./kaly_tools
```

Or if you want to manage repositories and install programs, then
execute:

``` bash
sudo ./kaly_tools
```

## 🛡️ Recommended Usage & Safety
- 🔒 Run in a controlled environment (VM or isolated network).
- 📚 Know your local laws — only test systems you own or have explicit permission to test.

## 🧩 Contribution
- ✨ Contributions welcome: bug fixes, tool additions, docs improvements.
- 🔁 Please open issues or PRs with clear descriptions and rationale.

## ⚖️ License

kaly_tools - kali linux pentesting tools installer<br>
Copyright (C) 2021-present M.H. Rahman Kwoshik

This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a [copy](LICENSE.txt) of the GNU General Public License along with this program. If not, see <https://www.gnu.org/licenses/>.
