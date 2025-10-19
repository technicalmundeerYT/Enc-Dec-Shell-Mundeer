#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# author : @TechnicalMundeer
# Ready-to-run (Python 3) for Termux

import os
import shutil
import subprocess

# Colors
N = '\033[0m'
W = '\033[1;37m'
R = '\033[1;31m'
G = '\033[1;32m'

ask = G + '[' + W + '?' + G + '] ' + N
sukses = G + '[' + W + '√' + G + '] ' + N
eror = R + '[' + W + '!' + R + '] ' + N

banner = u"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠠⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣖⢄⡀⠀⡀⠀⠀⢀⣢⡀⠀⠀⠀⠀⠀⠀⢀⡠⡠⠔⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⠻⢷⡭⣟⣿⣭⣷⣟⣌⠷⠀⣀⣠⠴⠖⠊⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⡝⢖⣞⣳⣿⣽⣿⠿⣏⠹⣶⠶⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⢻⢧⣿⣟⣯⠯⢋⠀⣟⣤⣿⠀⠀⠀⠀⠀⠀⠀⣠⡐⢈⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣷⡻⣟⠷⣛⣵⣿⡟⣰⢟⣏⣿⠀⠀⠀⠀⠔⠒⠋⠁⠀⠀⠑⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⣀⣴⣼⠿⢻⣿⡿⢧⢾⡿⢞⣾⡝⢨⠋⢹⣻⣰⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠂⠂⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣵⠞⠋⠉⠀⠀⠈⢺⣿⣿⣗⣯⢽⡿⣜⢷⣅⠀⣿⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠠⡑⢀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⡼⠃⠀⠀⠀⠀⠀⠀⠀⣿⣼⣿⣟⠇⠻⡍⠀⢉⡿⢟⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠐⣁⡄
⠀⠀⠀⠀⠀⠀⠠⢂⡞⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⣧⣐⣴⣷⣇⣾⠵⠊⢙⣏⡟⠢⡂⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣂⡴⠞⠁⠀
⠀⠀⠀⠀⠀⠀⣠⠏⠀⠀⠀⠀⠀⠀⢀⠐⢘⣧⣿⣏⣟⣞⣹⠟⠋⠉⠀⠀⣠⠞⢘⢧⠀⣷⢡⣽⣞⢰⡶⣆⣀⣀⣤⡾⠟⠉⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⠋⠀⠀⠀⢀⣤⣴⢶⣮⠔⠺⣛⣿⡟⠿⡩⣉⠀⠀⠀⠀⢲⠉⢀⡜⢸⡔⠛⢬⣭⣿⡎⠇⡽⢹⡿⠟⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠂⡼⠃⠀⠀⣠⡾⠊⡷⢯⣁⣸⡿⠛⣍⢓⣽⠦⡀⠀⠙⠀⡀⠠⠇⠠⠞⠠⣊⢺⢭⣳⢹⣿⡹⠀⢱⣸⠘⣂⠀⠀⠀⠀⠀⠀⠀
⠀⠠⢀⡞⠀⠀⠀⣰⠿⡁⢰⠏⠋⢹⠀⣹⣷⣿⠋⣥⢁⣾⠞⣒⣤⣈⡚⡄⣂⡥⢈⢳⡜⡆⣷⣏⠋⠿⣂⢩⢷⢄⠰⣆⡀⠀⠀⠀⠀⠀
⠐⢄⡙⠀⠀⠀⢀⡿⡟⣷⢾⣰⣤⡙⠀⠏⡼⠋⣳⣾⡋⢖⢧⡾⡋⢰⡚⡓⢈⡿⣼⢃⣽⠿⡣⡐⢊⠔⡴⡆⣶⣫⠍⢠⠇⠀⠀⠀⠀⠀
⠀⠀⠉⠻⣦⡀⡲⡟⢉⣁⡤⢀⣅⠙⢴⡟⠁⢴⠋⠀⡽⣿⣿⣶⣉⠱⡇⣟⣡⣴⡿⡏⠨⠢⡀⠈⢰⠘⣡⠇⡜⢀⡄⠞⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠙⢯⣏⠋⠉⠁⠙⠢⢓⠞⡜⣨⠃⠠⡚⠈⢀⡣⢋⠍⣻⣿⡯⣡⡋⠀⠐⠢⠀⠨⡠⠂⠁⠚⠓⠚⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠘⠷⢄⠀⠀⠀⢡⠋⡰⠀⡔⠊⠀⣔⠃⠰⠣⣾⠟⠙⠿⣿⠦⡠⠂⠀⢒⠔⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⠄⠀⠀⠀⠂⠌⠐⢠⠂⡈⠀⠔⢎⠳⣦⡊⣴⣯⡎⠊⠄⠈⠐⠁⠀⠀⠀⠀⠀⠀
"""

banner2 = "   {}[{}1{}]{} Encrypt      {}[{}2{}]{} Decrypt{}".format(G, W, G, W, G, W, G, W, N)

def check_command(cmd):
    return shutil.which(cmd) is not None

def encrypt():
    try:
        script = input(ask + "Script path > ").strip()
        if not script or not os.path.isfile(script):
            print(eror + " File not found or path empty.")
            return

        output = input(ask + "Output path > ").strip()
        if not output:
            print(eror + " Output path required.")
            return

        if not check_command("bash-obfuscate"):
            print(eror + " 'bash-obfuscate' not found. Install via: npm i -g bash-obfuscate")
            return

        ret = subprocess.run(["bash-obfuscate", script, "-o", output],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if ret.returncode == 0:
            print(sukses + "Done. Output: {}".format(output))
        else:
            print(eror + " Failed to obfuscate. {}".format(ret.stderr.strip()))

    except KeyboardInterrupt:
        print("\n" + eror + " Stopped by user!")
    except Exception as e:
        print(eror + " Exception: {}".format(e))

def decrypt():
    try:
        sc = input(ask + "Script path > ").strip()
        if not sc:
            print(eror + " No script path provided.")
            return
        if not os.path.isfile(sc):
            print(eror + " File not found: {}".format(sc))
            return

        with open(sc, 'r', encoding='utf-8', errors='ignore') as f:
            filedata = f.read()

        newdata = filedata.replace("eval", "echo")

        out = input(ask + "Output path > ").strip()
        if not out:
            print(eror + " No output path provided.")
            return

        with open(out, 'w', encoding='utf-8') as f:
            f.write(newdata)

        tes = "tes.sh"
        try:
            with open(tes, "w", encoding='utf-8') as tf:
                subprocess.run(["bash", out], stdout=tf, stderr=subprocess.DEVNULL, check=False)
            os.replace(tes, out)
        except Exception:
            pass

        print(sukses + "Done. Output saved to: {}".format(out))

    except KeyboardInterrupt:
        print("\n" + eror + " Stopped by user!")
    except Exception as e:
        print(eror + " Exception: {}".format(e))

def main():
    os.system("clear")
    print(G + banner + N)
    print(G + "Owner: Technical Mundeer" + N)
    print(banner2)

    try:
        takok = input("Choose > ").strip()
        if takok in ("1", "01"):
            encrypt()
        elif takok in ("2", "02"):
            decrypt()
        else:
            print(eror + " Wrong input")
    except KeyboardInterrupt:
        print("\n" + eror + " Exiting.")

if __name__ == "__main__":
    main()
