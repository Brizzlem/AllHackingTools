import requests
import os
import time
import random
import sys

os.system("clear")
os.system("clear && bash Logo.sh")

print("  \033[1;34m[ 01 ] >> \033[1;36;40mZphisher - An automated phishing tool with 30+ templates")
print("  \033[1;34m[ 02 ] >> \033[1;36;40mShellphish - Modded version of shellphish")
print("  \033[1;34m[ 03 ] >> \033[1;36;40mSayCheese - Grab target's webcam shots by link")
print("  \033[1;34m[ 04 ] >> \033[1;36;40mBlackPhish - It's easy phishing tool")
print("  \033[1;34m[ 05 ] >> \033[1;36;40mUserRecon - find people from social")
print("  \033[1;34m[ 06 ] >> \033[1;36;40mMask Phish - An masking phishing url")
print("  \033[1;34m[ 07 ] >> \033[1;36;40mSeeker - Accurately Locate Smartphones")
print("  \033[1;34m[ 08 ] >> \033[1;36;40mAIOPhish - A Social Toolkit for phishing")
print("  \033[1;34m[ 09 ] >> \033[1;36;40mISeeYou - Find the exact location of the users")
print("  \033[1;34m[ 10 ] >> \033[1;36;40mBlackEye - The ultimate phishing tool with 38 websites available!")
print("  \033[1;34m[ 11 ] >> \033[1;36;40mNPhish - Phishing Tool with 60+ Phishing Sites")
print("  \033[1;34m[ 12 ] >> \033[1;36;40mPyPhisher - Easy to use phishing tool with 77+ website templates.")
print("  \033[1;34m[ 13 ] >> \033[1;36;40mExit System - log out AllHackingTools")
print("  \033[1;34m[ 14 ] >> \033[1;36;40mBack To MainMenu")

op=int(input("Phish1ng: "))

if(op==1):
 os.system("clear")
 os.system("cd zphisher && bash zphisher.sh && cd .. && python3 MainMenu.py")
elif(op==2):
 os.system("clear")
 os.system("cd ShellPhish && bash shellphish.sh && cd .. && python3 MainMenu.py")
elif(op==3):
 os.system("clear")
 os.system("cd saycheese && bash saycheese.sh && cd .. && python3 MainMenu.py")
elif(op==4):
 os.system("clear")
 os.system("cd BlackPhish && sudo python2 blackphish.py && cd .. && python3 MainMenu.py")
elif(op==5):
 os.system("clear")
 os.system("bash Castom/userrecon.sh && python3 MainMenu.py")
elif(op==6):
 os.system("clear")
 os.system("cd Mask-Phish.Termux && bash Mask-Phish.sh && cd .. && python3 MainMenu.py")
elif(op==7):
 os.system("clear")
 os.system("")
 print("Open a second window in Termux and run ngrok on port 8080: ./ngrok http 8080")
 time.sleep(1.4)
 print("Warning AllHackingTools has already downloaded ngrok")
 time.sleep(2.3)
 os.system("cd seeker && python2 seeker.py -t manual && cd .. && python3 MainMenu.py")
elif(op==8):
 os.system("clear")
 os.system("cd AIOPhish && bash aiophish.sh && cd .. && python3 MainMenu.py")
elif(op==9):
 os.system("clear")
 os.system("cd I-See-You && ./ISeeYou.sh && cd .. && python3 MainMenu.py")
elif(op==10):
 os.system("clear")
 os.system("cd blackeye && bash blackeye.sh && cd .. && python3 MainMenu.py")
elif(op==11):
 os.system("clear")
 os.system("NPhish")
elif(op==12):
 os.system("clear")
 os.system("pyphisher")
elif(op==13):
 time.sleep(0.2)
 print("\033[1;31;40mQuiting System...")
 sys.exit()
elif(op==14):


 os.system("python3 MainMenu.py")
else:
 print("\033[1;31;40mInvalid input. Reloading Tools") 
 time.sleep(1.6)


 os.system("python3 Files/PhishingMenu.py")
 
