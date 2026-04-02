#!/usr/bin/env python3

import hashlib
import argparse
import os
from colorama import Fore, init
from tqdm import tqdm

init(autoreset=True)

def banner():
    print(Fore.CYAN + """
████████╗██████╗ ██╗██████╗ ██████╗ ██╗   ██╗
╚══██╔══╝██╔══██╗██║██╔══██╗██╔══██╗██║   ██║
   ██║   ██████╔╝██║██████╔╝██████╔╝██║   ██║
   ██║   ██╔══██╗██║██╔═══╝ ██╔═══╝ ██║   ██║
   ██║   ██║  ██║██║██║     ██║     ╚██████╔╝
   ╚═╝   ╚═╝  ╚═╝╚═╝╚═╝     ╚═╝      ╚═════╝
""")
    print(Fore.YELLOW + "TrippyFinder v4.0 - Hash Cracker\n")

def detect_hash(hash_value):
    if len(hash_value) == 32:
        return "md5"
    elif len(hash_value) == 64:
        return "sha256"
    return None

def crack_hash(target_hash, wordlist):

    if not os.path.exists(wordlist):
        print(Fore.RED + "Wordlist not found.")
        return

    hash_type = detect_hash(target_hash)

    if not hash_type:
        print(Fore.RED + "Unknown hash type.")
        return

    print(Fore.YELLOW + f"Detected hash: {hash_type}")

    with open(wordlist, "r", errors="ignore") as file:
        words = file.readlines()

    for word in tqdm(words, desc="Cracking", unit="word"):
        word = word.strip()

        if hash_type == "md5":
            hashed = hashlib.md5(word.encode()).hexdigest()
        else:
            hashed = hashlib.sha256(word.encode()).hexdigest()

        if hashed == target_hash:
            print(Fore.GREEN + f"\nPASSWORD FOUND: {word}")

            with open("cracked.txt", "w") as f:
                f.write(word)

            print(Fore.CYAN + "Saved to cracked.txt")
            return

    print(Fore.RED + "\nPassword not found.")

def main():

    parser = argparse.ArgumentParser(description="TrippyFinder Hash Tool")

    parser.add_argument("-c", "--crack", help="Hash to crack")
    parser.add_argument("-w", "--wordlist", help="Wordlist path")

    args = parser.parse_args()

    banner()

    if args.crack and args.wordlist:
        crack_hash(args.crack, args.wordlist)

    else:
        print("Usage:")
        print("python trippyfinder.py -c <hash> -w <wordlist>")

if __name__ == "__main__":
    main()
