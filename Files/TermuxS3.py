import requests
import os
import time
import random
import sys

os.system("clear")
os.system("clear && bash Logo.sh")
os.system("cd && bash AllHackingTools/.desing/desingpanel/desingpanel3.sh")

op=int(input("TermUxPane1: "))

if(op==1):
 os.system("clear")
 os.system("bash Files/ViewS.sh")
elif(op==2):


 os.system("w3m http://google.com/")
 os.system("python3 Files/TermuxS2.py")
elif(op==3):
 os.system("")
 os.system("termux-battery-status")
 os.system("python3 src/Timer.py")
 os.system("python3 src/aboutMenu.py")
elif(op==4):


 os.system("bash src/PassGenerator.sh")
 os.system("python3 Files/TermuxS3.py")
elif(op==5):


 os.system("termux-style")
 os.system("python3 Files/TermuxS3.py")
elif(op==7):


 os.system("bash src/Inf.sh")
 os.system("python3 Files/HelpTermuxMenu.py")
elif(op==6):

 os.system("cd .. && cd usr/var/log/apt && rm -r history.log && rm -r term.log && rm -r eipp.log.xz && cd .. && rm -r alternatives.log")
 time.sleep(0.5)
 print("\033[1;31;40mTermux logs has been cleaned...")
 time.sleep(0.6)
 os.system("python3 Files/TermuxS3.py")
elif(op==8):
 os.system("cd TermuxBackupTools && ./rewind -b")
elif(op==9):
 os.system("cd TermuxBackupTools && ./rewind -r")
elif(op==10):
 os.system("cd && pkg clean && apt clean && python3 MainMenu.py")
elif(op==11):
 os.system("bash src/Inf.sh && python3 src/BannerType.py")
elif(op==12):
 os.system("python src/CheckPackages.py && python3 Files/TermuxS3.py")
elif(op==13):
 os.system("cp -r Termux-os /data/data/com.termux/files/home && cd && cd Termux-os && bash TermuxNewKeys.sh && cd .. && python3 Files/TermuxS3.py")
elif(op==14):
 time.sleep(0.2)
 print("\033[1;31;40mQuiting System...")
 time.sleep(0.7)
elif(op==15):


 os.system("python3 MainMenu.py")
else:
 print("\033[1;31;40mInvalid input. Reloading Tools") 
 time.sleep(1.6)


 os.system("python3 Files/TermuxS.py")
