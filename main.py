#############################################################
# Instasploit v4.0
# Title: instasploit instagram deep exploration tool
# Author: Anezatra Katedram
# System request: Linux Version(Debian/Ubuntu) and Win64/32
# Terminal: Linux
# Description: Instagram deep knowledge gathering
# Last update: 7/12/2025 Bugs fixed - New features
# Generated: -
#############################################################

import os
import re
import sys
import time
import lzma
import json
import glob
import random
import pygame
import colorama
import requests
import platform
import datetime
import itertools
import threading
import instaloader

from uuid import uuid4
from getpass import getpass
from googlesearch import search
from colorama import Fore, Back, Style
from instaloader import Instaloader, Profile

current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def play_alert_sound():
    pygame.mixer.init()
    pygame.mixer.music.load("sounds/alert.mp3")
    pygame.mixer.music.play()

def play_start_sound():
    pygame.mixer.init()
    pygame.mixer.music.load("sounds/start.mp3")
    pygame.mixer.music.play()

def play_command():
    pygame.mixer.init()
    pygame.mixer.music.load("sounds/command.mp3")
    pygame.mixer.music.play()

def get_session_id(username, password):

    headers = {

        "Host": "i.instagram.com",
        "X-Ig-Connection-Type": "WiFi",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Ig-Capabilities": "36r/Fx8=",
        "User-Agent": "Instagram 159.0.0.28.123 (iPhone8,1; iOS 14_1; en_SA@calendar=gregorian; ar-SA; scale=2.00; 750x1334; 244425769) AppleWebKit/420+",
        "X-Ig-App-Locale": "en",
        "X-Mid": "Ypg64wAAAAGXLOPZjFPNikpr8nJt",
        "Content-Length": "778",
        "Accept-Encoding": "gzip, deflate"
        }
    data = {

            "username":username,
            "reg_login":"0",
            "enc_password":f"#PWD_INSTAGRAM:0:&:{password}",
            "device_id":uuid4(),
            "login_attempt_count":"0",
            "phone_id":uuid4()
            }
    url = "https://i.instagram.com/api/v1/accounts/login/"

    response = requests.post(url=url,headers=headers,data=data)

    session_id = response.cookies.get("sessionid")
    return session_id

def os_shell():
    while True:
        command = input("instasploit> ")
        if command == "commands" or command == "help":
            play_command()
            print("\n=====================================================================")
            print("  COMMAND         DESCRIPTION                                        ")
            print("=====================================================================\n")
            print("- commands        List all commands                                  ")
            print("- sessions        List all sessions                                  ")
            print("- cookies         Clear all cookies                                  ")
            print("- connect         Connecting to target                               ")
            print("- execute         Execute shell commands                             ")
            print("- manual          View program all information                       ")
            print("- leave           Log out by typing leave or exit                    ")
            print("- clear           Clear all screen                                 \n")
            
        elif command == "sessions":
            play_command()
            print("\n=====================================================================")
            print("  TARGET          INFORMATION                                        ")
            print("=====================================================================\n")
            print("[-] No connected from target                                            \n")
        
        elif command == "connect":
            play_command()
            shell()
        
        elif command == "manual":
            play_command()
            print("\n[*] Getting information...")
            time.sleep(1)
            print("\n=====================================================================")
            print("  INFO            DESCRIPTION                                        ")
            print("=====================================================================\n")
            print("- version:        v2.0                                               ")        
            print("- Module:         Instaloader PyPI Instagram Api                     ")
            print("- coder:          Anezatra Katedram                                  ")
            print("- platform:       {}\n".format(platform.system()))                              
           
            
        elif command == "leave":
            play_command()
            print("\n[-] Program shutdown\n")
            time.sleep(1)
            sys.exit()
        
        elif command == "execute":
            play_command()
            exec = input("\n[*] Execute: ")
            os.system(exec)
        
        elif command == "cookies":
            play_command()
            print("\n[*] Clearing Instaloader cookies...\n")
            os.system("rm -rf ~/.config/instaloader/*")
            print("[+] Cookies have been successfully cleared\n")
        
        elif command == "reboot":
            play_command()
            print("\n[*] Rebooting...")
            time.sleep(2)
            main()
        
        elif command == "about":
            play_command()
            print("\n[*] Getting about...")
            time.sleep(1)
            print("\n=====================================================================")
            print("  INFO            DESCRIPTION                                        ")
            print("=====================================================================\n")
            print("- Coder:          Anezatra Katedram                                  ")
            print("- Contact:        Instagram: xx___xxbora_anezatraxx___x              ")
            print("- Email:          anezatra@gmail.com                                 ")
            print("- Note:           Please let me know if you find a bug in the program\n")

        elif command == "clear":
            play_command()
            if platform.system() == "Windows":
                os.system("cls")
            elif platform.system() == "Linux":
                os.system("clear")

shell_num = 0

def reaction(target, username, L):

    global shell_num

    print()
    print(f"{Fore.RED + Back.WHITE}CONNECTING TO TARGET{Style.RESET_ALL}")
    print("\n[*] Connecting to: https://instagram.com/" + target + "/...")
    try:
        profile = instaloader.Profile.from_username(L.context, target)
        response = requests.get(f"https://www.instagram.com/{target}/")
        
        total_sent_bytes = len(response.content)
        print(f"[*] Sending stage {total_sent_bytes} of {total_sent_bytes} bytes...", end='\r')
        
    except Exception:
        print(f"\n{Fore.RED + Back.WHITE}SYSTEM CRITICAL{Style.RESET_ALL}")
        print("\n[-] Connection failure: no target or server error")
        print(f"[-] Login completed, but the command shell could not be opened\n")
        play_alert_sound()
        time.sleep(10)
        os_shell()
    
    time.sleep(1)
    print("[+] Successfully connected on target: " + target)
    shell_num += 1
    print(f"[+] Command shell {shell_num} sessions opened at: {current_time}" + "\n")
        
    while True:
        command = input("instasploit(" + Fore.RED + target + Style.RESET_ALL + ")> ")
    
        if command == "commands" or command == "help":
            play_command()
            print("\n=====================================================================")
            print("  COMMAND         DESCRIPTION                                        ")
            print("=====================================================================\n")
            print("- commands        List all commands                                  ")
            print("- sessions        List all sessions                                  ")
            print("- reconnect       Reconnectin to target                              ")
            print("- diconnect       Disconnecting target                               ")
            print("- execute         execute shell commands                             ")
            print("- target          Connecting to another user                         ")
            print("- manual          View program all information                       ")
            print("- leave           Log out by typing leave or exit                    ")
            print("- clear           Clear all screen                                   ")
            print("- radar           Watch who your target is following live            ")
            print("- check           Get connection check by destination                ")
            print("- addrss          Get all registered addressed by target photos      ")
            print("- captions        Get user's photos captions                         ")
            print("- comments        Get total comments of target's posts               ")
            print("- followers       Get target followers                               ")
            print("- followings      Get users followed by target                       ")
            print("- fwersemail      Get email of target followers                      ")
            print("- fwingsemail     Get email of users followed by target              ")
            print("- fwersnumber     Get phone number of target followers               ")
            print("- fwingsnumber    Get phone number of users followed by target       ")
            print("- hashtags        Get hashtags used by target                        ")
            print("- info            Get target info                                    ")
            print("- likes           Get total likes of target's posts                  ")
            print("- mediatype       Get user's posts type (photo or video)             ")
            print("- photodes        Get description of target's photos                 ")
            print("- photos          Download user's photos in output folder            ")
            print("- propic          Download user's profile picture                    ")
            print("- hiddens         Get the username hidden in the target story        ")
            print("- stories         Download user's stories                            ")
            print("- tagged          Get list of users tagged by target                 ")
            print("- wcommented      Get a list of user who commented target's photos   ")
            print("- wtagged         Get a list of user who tagged target               ")
            print("- scrapper        Get all data of the target with Dorks              ")
            print("- tlikes          Get the likes of the entered person                ")
            print("- tcommnets       Get comments made by the entered person            ")
            print("- tfwilikes       Get posts that target followers like               ")
            print("- tfwicomment     Get comments the target makes on their followers   ")
            print("- ltfollowed      Get who followed the target last                   ")
            print("- ltiked          Get who liked the target's post last               ")
            print("- tunfollowers    Get users who are not following the target         ")
            print("- tdontlikers     Get users who follow the goal but do not like the post ")
            print("- leave           Leave this program and exit                        \n")

        elif command == "addrss":
            play_command()
            print("\n[*] Executing command: addrss ...\n")
            profile = instaloader.Profile.from_username(L.context, target)
            posts = profile.get_posts()
            count = 0
            printed_header = False
        
            for post in posts:
                caption = post.caption
                location = post.location
                if location is not None:
                    count += 1
                    if not printed_header:  
                        print("================================================================== ")
                        print("                        TARGET LOCATION                            ")     
                        print("==================================================================\n")
                        printed_header = True  
                    
                    print(f"[+] location: {location.name} post number: {post.shortcode} ")
                else:
                    if not printed_header:
                        print("================================================================== ")
                        print("                        TARGET LOCATION                            ")     
                        print("==================================================================\n")
                        printed_header = True
                        
                    print(f"[-] No location information found for post number: {post.shortcode}" + "\n")
                    
                if count == 1000:
                    break

        elif command == "radar": 
            play_command()
            print("\n[*] Executing command: radar...\n")
            print("================================================================== ")
            print("                              RADAR                                ")     
            print("==================================================================\n")

            interval = int(input("[*] Enter the interval time in seconds for checking changes: "))
            print()
            
            try:

                profile = instaloader.Profile.from_username(L.context, target)

                previous_follower_count = len(list(profile.get_followers()))
                previous_following_count = len(list(profile.get_followees()))

                print(f"[+] Initial follower count: {previous_follower_count}")
                print(f"[+] Initial following count: {previous_following_count}")

                while True:
                    try:

                        profile = instaloader.Profile.from_username(L.context, target)

                        current_follower_count = len(list(profile.get_followers()))
                        current_following_count = len(list(profile.get_followees()))

                        if current_follower_count != previous_follower_count:
                            print("\n[!] Follower count changed!")
                            print(f"[+] Previous follower count: {previous_follower_count}")
                            print(f"[+] Current follower count: {current_follower_count}\n")
                            previous_follower_count = current_follower_count

                        if current_following_count != previous_following_count:
                            print("\n[!] Following count changed!")
                            print(f"[+] Previous following count: {previous_following_count}")
                            print(f"[+] Current following count: {current_following_count}\n")
                            previous_following_count = current_following_count

                        time.sleep(interval) 

                    except Exception as e:
                        print(f"[!] An error occurred during radar check: {str(e)}")
                        time.sleep(interval) 

            except Exception as e:
                print(f"[!] An error occurred while loading profile: {str(e)}")

        elif command == "captions":
            play_command() 
            print("\n[*] Executing command: captions...\n")
            profile = instaloader.Profile.from_username(L.context, target)
            posts = profile.get_posts()
            count = 0
            printed_header = False  

            os.makedirs("output", exist_ok=True)
            output_file = open("output/captions.txt", "w", encoding="utf-8")

            for post in posts:
                caption = post.caption
                if caption is not None:
                    count += 1
                    if not printed_header:  
                        print("================================================================== ")
                        print("                         POST CAPTION                              ")     
                        print("==================================================================\n")
                        printed_header = True  

                        output_file.write("==================================================================\n")
                        output_file.write("                         POST CAPTION\n")
                        output_file.write("==================================================================\n\n")

                    text = f"[+] Post Number: {post.shortcode}\nCaption: {caption}\n\n"
                    print(text)
                    output_file.write(text)

                else:
                    if not printed_header:
                        print("================================================================== ")
                        print("                         POST CAPTION                            ")     
                        print("==================================================================\n")
                        printed_header = True

                        output_file.write("==================================================================\n")
                        output_file.write("                         POST CAPTION\n")
                        output_file.write("==================================================================\n\n")

                    text = f"[-] No caption found for post number: {post.shortcode}\n\n"
                    print(text)
                    output_file.write(text)
                    
                if count == 1000:
                    break

            output_file.close()


        elif command == "tcomments":
        
            print("\n[-] Module no loaded\n")

        elif command == "comments": 
            play_command()
            print("\n[*] Executing command: comments...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                posts = profile.get_posts()
                count = 0
                printed_header = False  

                os.makedirs("output", exist_ok=True)
                output_file = open("output/comments.txt", "w", encoding="utf-8")

                for post in posts:
                    comments = post.get_comments()

                    if comments:
                        count += 1
                        if not printed_header:
                            print("================================================================== ")
                            print("                         POST COMMENTS                              ")     
                            print("==================================================================\n")
                            printed_header = True  

                            # Dosyaya başlık
                            output_file.write("==================================================================\n")
                            output_file.write("                         POST COMMENTS\n")
                            output_file.write("==================================================================\n\n")

                        header_text = f"[+] Post Number: {post.shortcode}\nComments:\n"
                        print(header_text)
                        output_file.write(header_text)

                        for comment in comments:
                            line = f"{comment.owner.username}: {comment.text}\n"
                            print(line)
                            output_file.write(line)

                        print("\n")
                        output_file.write("\n")

                    else:
                        if not printed_header:
                            print("================================================================== ")
                            print("                         POST COMMENTS                            ")     
                            print("==================================================================\n")
                            printed_header = True

                            output_file.write("==================================================================\n")
                            output_file.write("                         POST COMMENTS\n")
                            output_file.write("==================================================================\n")

                        msg = f"[-] No comments found for post number: {post.shortcode}\n\n"
                        print(msg)
                        output_file.write(msg)

                    if count == 1000:
                        break

                output_file.close()

            except Exception as e:
                print(f"\n[!] Error: {e}")

        elif command == "followers":
            play_command()
            print("\n[*] Executing command: followers...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followers = profile.get_followers()
                count = 0
                printed_header = False 

                os.makedirs("output", exist_ok=True)
                output_file = open("output/followers.txt", "w", encoding="utf-8")

                for follower in followers:
                    count += 1
                    if not printed_header:  
                        print("================================================================== ")
                        print("                          FOLLOWERS                                 ")     
                        print("==================================================================\n")
                        printed_header = True

                        output_file.write("==================================================================\n")
                        output_file.write("                          FOLLOWERS\n")
                        output_file.write("==================================================================\n\n")

                    text = f"[+] Follower: {follower.username}\n\n"
                    print(text)
                    output_file.write(text)

                    if count == 5000:
                        break

                output_file.close()

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "followings":
            play_command()
            print("\n[*] Executing command: followings...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followings = profile.get_followees()
                count = 0
                printed_header = False

                os.makedirs("output", exist_ok=True)
                output_file = open("output/followings.txt", "w", encoding="utf-8")

                for following in followings:
                    count += 1
                    if not printed_header: 
                        print("================================================================== ")
                        print("                          FOLLOWINGS                                 ")     
                        print("==================================================================\n")
                        printed_header = True

                        output_file.write("==================================================================\n")
                        output_file.write("                          FOLLOWINGS\n")
                        output_file.write("==================================================================\n\n")

                    text = f"[+] Following: {following.username}\n\n"
                    print(text)
                    output_file.write(text)

                    if count == 5000:
                        break

                output_file.close()

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "fwersemail":
            play_command()
            print("\n[*] Executing command: fwersemail...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followers = profile.get_followers()

                os.makedirs("output", exist_ok=True)

                with open("output/fwersemail.txt", "w", encoding="utf-8") as output_file:

                    header_printed = False

                    for follower in followers:

                        # Email yakalama
                        email = re.findall(
                            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
                            follower.biography or ""
                        )

                        # ❗ Email yok → direkt atla
                        if not email:
                            continue

                        # ❗ İlk email bulunduğunda header bas
                        if not header_printed:
                            print("================================================================== ")
                            print("                       FOLLOWER EMAIL ADDRESSES                     ")
                            print("==================================================================\n")
                            header_printed = True

                            output_file.write("==================================================================\n")
                            output_file.write("                       FOLLOWER EMAIL ADDRESSES\n")
                            output_file.write("==================================================================\n\n")

                        # Email varsa yaz
                        text = f"[+] Follower: {follower.username} - Email: {email[0]}\n"
                        print(text)
                        output_file.write(text)

                    # Eğer hiç email yoksa
                    if not header_printed:
                        print("[-] No email addresses found.\n")
                        output_file.write("[-] No email addresses found.\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "fwingsemail":
            play_command()
            print("\n[*] Executing command: fwingsemail...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followings = profile.get_followees()

                os.makedirs("output", exist_ok=True)
                output_file = open("output/fwingsemail.txt", "w", encoding="utf-8")

                printed_header = False

                for following in followings:

                    email = re.findall(
                        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
                        following.biography or ""
                    )

                    if not email:
                        continue

                    if not printed_header:
                        print("================================================================== ")
                        print("                       FOLLOWING EMAIL ADDRESSES                    ")
                        print("==================================================================\n")
                        printed_header = True

                        output_file.write("==================================================================\n")
                        output_file.write("                       FOLLOWING EMAIL ADDRESSES\n")
                        output_file.write("==================================================================\n\n")

                    text = f"[+] Following: {following.username} - Email: {email[0]}\n"
                    print(text)
                    output_file.write(text)

                if not printed_header:
                    print("[-] No email addresses found.\n")
                    output_file.write("[-] No email addresses found.\n")

                output_file.close()

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "fwersnumber":
            play_command()
            print("\n[*] Executing command: fwersnumber...\n")

            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followers = profile.get_followers()

                output_file = f"output/{target}_followers_numbers.txt"
                found_numbers = 0

                phone_regex = re.compile(
                    r'(\+?\d{1,3}[-\s.]?)?(\(?\d{3}\)?[-\s.]?)?\d{3}[-\s.]?\d{4,6}'
                )

                with open(output_file, "w", encoding="utf-8") as f_out:
                    print("================================================================== ")
                    print("                      FOLLOWER PHONE NUMBERS                        ")
                    print("==================================================================\n")

                    for follower in followers:
                        try:
                            bio = follower.biography or ""
                        except:
                            continue  

                        matches = phone_regex.findall(bio)
                        numbers = ["".join(m) for m in matches if "".join(m).strip()]

                        if numbers:
                            for num in numbers:
                                line = f"[+] {follower.username} - Phone Number: {num}\n"
                                print(line)
                                f_out.write(line)
                                found_numbers += 1

                print(f"\n[*] Total numbers found: {found_numbers}")
                print(f"[*] Saved to: {output_file}\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "fwingsnumber":
            play_command()
            print("\n[*] Executing command: fwingsnumber...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followings = profile.get_followees()
                printed_header = False
                count = 0 
                output_file = f"output/{target}_followings_numbers.txt"
                with open(output_file, "w", encoding="utf-8") as f_out:

                    phone_regex = r"""
                        (?:
                            (?:\+?\d{1,3}[-.\s]?)?             
                            (?:\(?\d{3}\)?[-.\s]?)?          
                            \d{3}[-.\s]?\d{2}[-.\s]?\d{2,4}   
                        )
                    """

                    for following in followings:

                        bio = following.biography or ""
                        phone_number = re.findall(phone_regex, bio, re.VERBOSE)

                        if not phone_number:
                            continue

                        if not printed_header:
                            print("================================================================== ")
                            print("                      FOLLOWING PHONE NUMBERS                        ")
                            print("==================================================================\n")
                            printed_header = True

                        count += 1
                        line = f"[+] Following: {following.username} - Phone Number: {phone_number[0]}\n"
                        print(line)
                        f_out.write(line)

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "hashtags":
            play_command()
            print("\n[*] Executing command: hashtags...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                tagged_posts = profile.get_tagged_posts()
                hashtags = set()  

                os.makedirs("output", exist_ok=True)
                output_file = open("output/hashtags.txt", "w", encoding="utf-8")

                for post in tagged_posts:
                    for hashtag in post.caption_hashtags:
                        hashtags.add(hashtag)

                if len(hashtags) > 0:
                    print("================================================================== ")
                    print("                          TARGET HASHTAGS                           ")     
                    print("==================================================================\n")

                    output_file.write("==================================================================\n")
                    output_file.write("                          TARGET HASHTAGS\n")
                    output_file.write("==================================================================\n\n")

                    for hashtag in hashtags:
                        text = f"[+] Hashtag: #{hashtag}\n\n"
                        print(text)
                        output_file.write(text)

                else:
                    print("================================================================== ")
                    print("                          TARGET HASHTAGS                           ")     
                    print("==================================================================\n")
                    print("[-] No hashtag found\n")

                    output_file.write("==================================================================\n")
                    output_file.write("                          TARGET HASHTAGS\n")
                    output_file.write("==================================================================\n\n")
                    output_file.write("[-] No hashtag found\n")

                output_file.close()

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "info":
            play_command()
            print("\n[*] Executing command: info...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)

                os.makedirs("output", exist_ok=True)
                output_file = open("output/info.txt", "w", encoding="utf-8")

                printed_header = False

                if not printed_header:
                    print("================================================================== ")
                    print("                          TARGET INFO                           ")     
                    print("==================================================================\n")
                    printed_header = True

                    output_file.write("==================================================================\n")
                    output_file.write("                              TARGET INFO\n")
                    output_file.write("==================================================================\n\n")

                lines = [
                    f"[+] Full Name: {profile.full_name}\n",
                    f"[+] Username: {profile.username}\n",
                    f"[+] Biography: {profile.biography}\n",
                    f"[+] Website: {profile.external_url}\n",
                    f"[+] Number of Posts: {profile.mediacount}\n",
                    f"[+] Number of Followers: {profile.followers}\n",
                    f"[+] Number of Followees: {profile.followees}\n\n"
                ]

                for line in lines:
                    print(line, end="")
                    output_file.write(line)

                output_file.close()

            except Exception as e:
                print(f"[!] Error: {e}\n")


        elif command == "likes":
            play_command()
            print("\n[*] Executing command: likes...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                total_likes = 0
                post_count = 0

                output_dir = "output"
                os.makedirs(output_dir, exist_ok=True)
                output_file = os.path.join(output_dir, f"{target}_likes.txt")

                with open(output_file, "w", encoding="utf-8") as f:

                    for post in profile.get_posts():
                        total_likes += post.likes
                        post_count += 1

                    f.write("==================================================================\n")
                    f.write("                           TARGET LIKES                           \n")
                    f.write("==================================================================\n\n")

                    if post_count > 0:
                        avg_likes = total_likes / post_count
                        
                        f.write(f"[+] Total Likes: {total_likes}\n")
                        f.write(f"[+] Number of Posts: {post_count}\n")
                        f.write(f"[+] Average Likes per Post: {avg_likes:.2f}\n\n")

                        print(f"[+] Saved to: {output_file}\n")

                    else:
                        f.write("[-] No posts found\n\n")
                        print(f"[+] Saved to: {output_file}\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "mediatype":
            play_command()
            print("\n[*] Executing command: mediatype...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                photos_count = 0
                videos_count = 0
                for post in profile.get_posts():
                    if post.is_video:
                        videos_count += 1
                else:
                    photos_count += 1
                print("================================================================== ")
                print("                       TARGET MEDIA TYPE                           ")
                print("==================================================================\n")
                print(f"[+] Target has {photos_count} photos and {videos_count} videos\n")
            
            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "photodes":
            play_command()
            print("\n[*] Executing command: photodes...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                posts = profile.get_posts()

                output_dir = "output"
                os.makedirs(output_dir, exist_ok=True)
                output_file = os.path.join(output_dir, f"{target}_photodes.txt")

                printed_header = False

                with open(output_file, "w", encoding="utf-8") as f:

                    for post in posts:
                        if post.is_video:
                            continue

                        if not printed_header:
                            f.write("==================================================================\n")
                            f.write("                           PHOTO CAPTIONS                           \n")
                            f.write("==================================================================\n\n")
                            printed_header = True

                        f.write(f"[+] Caption of photo {post.shortcode}: {post.caption}\n\n")

                    if not printed_header:
                        f.write("==================================================================\n")
                        f.write("                           PHOTO CAPTIONS                           \n")
                        f.write("==================================================================\n\n")
                        f.write("No photos found\n\n")

                print(f"[+] Saved to: {output_file}\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "photos":
            play_command()
            print("\n[*] Executing command: photos...\n")

            try:
                profile = instaloader.Profile.from_username(L.context, target)

                output_dir = os.path.join("output", f"{target}_photos")
                os.makedirs(output_dir, exist_ok=True)

                L.dirname_pattern = output_dir
                L.filename_pattern = "{shortcode}"

                L.download_profile(profile, profile_pic=False, fast_update=False)

                print("[+] Download completed successfully!\n")
                print(f"[+] Saved in: {output_dir}\n")

            except Exception as e:
                print(f"[!] Error downloading photos: {e}\n")

        elif command == "propic":
            play_command()
            print("\n[*] Executing command: propic...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                pic_url = profile.profile_pic_url

                output_dir = "output/profile_pic"
                os.makedirs(output_dir, exist_ok=True)

                filename = os.path.join(output_dir, f"{target}_profile_pic.jpg")

                response = requests.get(pic_url)

                if response.status_code == 200:
                    with open(filename, "wb") as file:
                        file.write(response.content)
                    print("[+] Profile picture downloaded successfully!")
                    print(f"[+] Saved as: {filename}\n")
                else:
                    print("[-] Failed to download profile picture.\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "stories":
            play_command()
            print("\n[*] Executing command: stories ...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)

                output_dir = "output"
                os.makedirs(output_dir, exist_ok=True)

                L.download_stories(
                    userids=[profile.userid],
                    filename_target=output_dir
                )

                filename = os.path.join(output_dir, f"{target}_stories.jpg")

                print("[+] Stories downloaded successfully!")
                print(f"[+] Saved in: {output_dir}\n")

            except Exception as e:
                print(f"[!] Error downloading stories: {e}\n")


        elif command == "hiddens":

            def find_usernames(obj, found):
                """JSON içinde recursive username ara."""
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        if k == "username" and isinstance(v, str):
                            found.add(v)
                        find_usernames(v, found)
                elif isinstance(obj, list):
                    for item in obj:
                        find_usernames(item, found)

            play_command()
            print("\n[*] Executing command: hiddens ...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)

                output_dir = "output"
                os.makedirs(output_dir, exist_ok=True)

                L.download_stories(
                    userids=[profile.userid],
                    filename_target=output_dir
                )

                print("[+] Stories downloaded successfully!")
                xz_files = glob.glob(os.path.join(output_dir, "*.json.xz"))

                if not xz_files:
                    print("[-] No .json.xz story metadata found.\n")
                else:
                    print(f"[+] Found {len(xz_files)} story metadata files.\n")

                for xz_file in xz_files:

                    json_file = xz_file.replace(".xz", "")
                    print(f"[*] Extracting: {xz_file}")

                    with lzma.open(xz_file, "rt", encoding="utf-8") as f_in:
                        data = json.load(f_in)

                    with open(json_file, "w", encoding="utf-8") as f_out:
                        json.dump(data, f_out, indent=2, ensure_ascii=False)

                    print(f"[+] Extracted → {json_file}")

                    found = set()
                    find_usernames(data, found)

                    if target in found:
                        found.remove(target)

                    if found:
                        for u in found:
                            print(f"[+] Hidden Username found: {u}")
                        print()
                    else:
                        print("[!] No hidden username found in JSON.\n")

            except Exception as e:
                print(f"[!] Error downloading stories: {e}\n")



        elif command == "tagged":
            play_command()
            print("\n[*] Executing command: tagged...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                tagged_posts = profile.get_tagged_posts()
                printed_header = False

                output_folder = "output"
                os.makedirs(output_folder, exist_ok=True)
                output_file = f"{output_folder}/{target}_tagged.txt"

                with open(output_file, "w", encoding="utf-8") as f:

                    for post in tagged_posts:
                        if not printed_header:
                            header = (
                                "================================================================== \n"
                                "                      TAGGED PHOTOS OF TARGET                     \n"
                                "==================================================================\n"
                            )
                            print(header)
                            f.write(header)
                            printed_header = True

                        line = f"[+] Tagged photo by {post.owner_username} in {post.shortcode}\n\n"
                        print(line)
                        f.write(line)

                    if not printed_header:
                        header = (
                            "================================================================== \n"
                            "                      TAGGED PHOTOS OF TARGET                     \n"
                            "==================================================================\n"
                        )
                        print(header)
                        print("[-] No tagged photos found\n")
                        f.write(header)
                        f.write("[-] No tagged photos found\n")

                print(f"[+] Saved in: {output_file}\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")


        elif command == "wcommented":
            play_command()
            print("\n[*] Executing command: wcommented...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                commenters = {}

                output_folder = "output"
                os.makedirs(output_folder, exist_ok=True)
                output_file = f"{output_folder}/{target}_wcommented.txt"

                for post in profile.get_posts():
                    for comment in post.get_comments():
                        commenter = comment.owner
                        if commenter.username in commenters:
                            commenters[commenter.username] += 1
                        else:
                            commenters[commenter.username] = 1

                with open(output_file, "w", encoding="utf-8") as f:

                    if len(commenters) > 0:
                        sorted_commenters = sorted(commenters.items(), key=lambda x: x[1], reverse=True)

                        header = (
                            "================================================================== \n"
                            "                        WHO COMMENTED MOST                         \n"
                            "==================================================================\n"
                        )
                        print(header)
                        f.write(header)

                        for commenter, count in sorted_commenters:
                            line = f"[+] {commenter} commented {count} times on target's posts\n\n"
                            print(line)
                            f.write(line)

                    else:
                        header = (
                            "================================================================== \n"
                            "                        WHO COMMENTED MOST                         \n"
                            "==================================================================\n"
                        )
                        print(header)
                        print("[-] No comments found on target's posts\n")
                        f.write(header)
                        f.write("[-] No comments found on target's posts\n")

                print(f"[+] Saved in: {output_file}\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "wtagged":
            play_command()
            print("\n[*] Executing command: wtagged...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                taggers = {}

                output_folder = "output"
                os.makedirs(output_folder, exist_ok=True)
                output_file = f"{output_folder}/{target}_wtagged.txt"

                for post in profile.get_tagged_posts():
                    for tag in post.caption_mentions:
                        tagger = tag
                        if tagger in taggers:
                            taggers[tagger] += 1
                        else:
                            taggers[tagger] = 1

                with open(output_file, "w", encoding="utf-8") as f:

                    header = (
                        "================================================================== \n"
                        "                        WHO TAGGED THE TARGET                      \n"
                        "==================================================================\n\n"
                    )
                    print(header)
                    f.write(header)

                    if len(taggers) > 0:
                        sorted_taggers = sorted(taggers.items(), key=lambda x: x[1], reverse=True)

                        for tagger, count in sorted_taggers:
                            line = f"[+] {tagger} tagged the target {count} times\n\n"
                            print(line)
                            f.write(line)

                    else:
                        print("[-] No tags found on the target\n")
                        f.write("[-] No tags found on the target\n")

                print(f"[+] Saved in: {output_file}\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "scrapper":
            play_command()
            print("\n[*] Executing command: scrapper ...\n")
            try:
                query = f"site:instagram.com intext:'{target}'"

                output_folder = "output"
                os.makedirs(output_folder, exist_ok=True)
                output_file = f"{output_folder}/{target}_scrapper.txt"

                header = (
                    "================================================================== \n"
                    "                         SCRAPPER RESULT                           \n"
                    "==================================================================\n\n"
                )

                print(header)

                results = list(search(query, tld="co.in", num=10, stop=10, pause=2))

                with open(output_file, "w", encoding="utf-8") as f:
                    f.write(header)

                    if results:
                        for result in results:
                            line = f"[*] Data found: {result}\n"
                            print(line)
                            f.write(line)
                    else:
                        print("[-] No open source data\n")
                        f.write("[-] No open source data\n")

                    f.write("\n==================================================================\n")

                print(f"[+] Saved in: {output_file}\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "tlikes":
            play_command()
            print("\n[*] Executing command: tlikes...\n")
            try:
                target_user = input("[*] Enter target username: ")
                user = instaloader.Profile.from_username(L.context, target_user)
                user_posts = user.get_posts()

                likes = {}

                output_path = os.path.join("output", f"tlikes_{target_user}.txt")
                with open(output_path, "w", encoding="utf-8") as f:

                    f.write("==================================================================\n")
                    f.write("                          TARGET LIKES                             \n")
                    f.write("==================================================================\n\n")

                    print("================================================================== ")
                    print("                          TARGET LIKES                             ")
                    print("==================================================================\n")

                    for post in user_posts:
                        for like in post.get_likes():
                            if like.username == target:

                                if user.username in likes:
                                    likes[user.username].append(post)
                                else:
                                    likes[user.username] = [post]

                                print(f"[+] {target} liked a post of {user.username} (Post ID: {post.shortcode})")
                                f.write(f"[+] {target} liked a post of {user.username} (Post ID: {post.shortcode})\n")

                        time.sleep(5)

                    if not likes:
                        print("[-] No likes found\n")
                        f.write("[-] No likes found\n")

                    print("\n==================================================================\n")
                    f.write("\n==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

                        
                if len(likes) > 0:
                    print("================================================================== ")
                    print(f"            USERS WHO LIKED {target}'s POSTS                      ")     
                    print("==================================================================\n")
                    for user, posts in likes.items():
                        print(f"[+] {user} liked the following posts of {target}:")
                        for post in posts:
                            print(f"    - {post.url}" + "\n")
                        print("")
                else:
                    print(f"[-] No posts liked by {target}" + "\n")
            
            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "tcomments":
            play_command()
            print("\n[*] Executing command: tcomments...\n")
            try:
                target_user = input("[*] Enter the target username: ")
                user = instaloader.Profile.from_username(L.context, target_user)
                user_posts = user.get_posts()

                comments = {}

                output_path = os.path.join("output", f"tcomments_{target_user}.txt")
                with open(output_path, "w", encoding="utf-8") as f:

                    f.write("==================================================================\n")
                    f.write(f"            USERS WHO COMMENTED ON {target}'s POSTS               \n")
                    f.write("==================================================================\n\n")

                    for post in user_posts:
                        for comment in post.get_comments():
                            if comment.owner.username == target:
                                if user.username in comments:
                                    comments[user.username].append(comment)
                                else:
                                    comments[user.username] = [comment]

                                print(f"[+] {target} commented on {user.username}'s post (Post ID: {post.shortcode})")
                                print(f"    - {comment.text}\n")

                                f.write(f"[+] {target} commented on {user.username}'s post (Post ID: {post.shortcode})\n")
                                f.write(f"    - {comment.text}\n\n")

                        time.sleep(5)

                    if comments:
                        print("================================================================== ")
                        print(f"            USERS WHO COMMENTED ON {target}'s POSTS               ")     
                        print("==================================================================\n")

                        for username, cmts in comments.items():
                            print(f"[+] {username} received comments from {target}:")
                            f.write(f"[+] {username} received comments from {target}:\n")

                            for comment in cmts:
                                print(f"    - {comment.text}\n")
                                f.write(f"    - {comment.text}\n\n")

                            print("")
                            f.write("\n")

                    else:
                        print(f"[-] No comments made by {target}\n")
                        f.write(f"[-] No comments made by {target}\n")

                    f.write("==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "tfwilikes":
            play_command()
            print("\n[*] Executing command: tfwilikes...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followees = set(profile.get_followees())
                liked_posts = {}

                output_path = os.path.join("output", f"tfwilikes_{target}.txt")
                os.makedirs("output", exist_ok=True)

                with open(output_path, "w", encoding="utf-8") as f:

                    f.write("==================================================================\n")
                    f.write("   USERS WHO LIKED THE FOLLOWEES' POSTS OF TARGET\n")
                    f.write("==================================================================\n\n")

                    for followee in followees:
                        print(f"[+] Getting {followee.username}'s liked posts...")
                        f.write(f"[+] Getting {followee.username}'s liked posts...\n")

                        for post in followee.get_posts():
                            if post.likes > 0 and post.owner_username == target:
                                if followee.username in liked_posts:
                                    liked_posts[followee.username].append(post)
                                else:
                                    liked_posts[followee.username] = [post]

                    if liked_posts:
                        print("================================================================== ")
                        print("   USERS WHO LIKED THE FOLLOWEES' POSTS OF TARGET")
                        print("==================================================================\n")

                        for followee, posts in liked_posts.items():
                            print(f"[+] {followee} liked the following posts of the target:")
                            f.write(f"[+] {followee} liked the following posts of the target:\n")

                            for post in posts:
                                print(f"    - {post.url}")
                                f.write(f"    - {post.url}\n")

                            print("")
                            f.write("\n")

                    else:
                        print("================================================================== ")
                        print("   USERS WHO LIKED THE FOLLOWEES' POSTS OF TARGET")
                        print("==================================================================\n")
                        print("[-] No likes found on the followees' posts of the target\n")

                        f.write("[-] No likes found on the followees' posts of the target\n")

                    f.write("==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "tfwicomment":
            play_command()
            print("\n[*] Executing command: tfwicomment...\n")
            try:
                profile = instaloader.Profile.from_username(L.context, target)
                followees = set(profile.get_followees())
                commented_posts = {}

                output_path = os.path.join("output", f"tfwicomment_{target}.txt")
                os.makedirs("output", exist_ok=True)

                with open(output_path, "w", encoding="utf-8") as f:

                    f.write("==================================================================\n")
                    f.write("     USERS WHO COMMENTED ON FOLLOWEES' POSTS OF TARGET\n")
                    f.write("==================================================================\n\n")

                    for followee in followees:
                        print(f"[+] Getting {followee.username}'s commented posts...")
                        f.write(f"[+] Getting {followee.username}'s commented posts...\n")

                        for post in followee.get_posts():
                            comments = post.get_comments()

                            for comment in comments:
                                if comment.owner_username == target:
                                    if followee.username not in commented_posts:
                                        commented_posts[followee.username] = []
                                    commented_posts[followee.username].append((post.url, comment.text))

                    if commented_posts:
                        print("================================================================== ")
                        print("     USERS WHO COMMENTED ON FOLLOWEES' POSTS OF TARGET")
                        print("==================================================================\n")

                        for followee, posts_comments in commented_posts.items():
                            print(f"[+] {followee} commented on the following posts:")
                            f.write(f"[+] {followee} commented on the following posts:\n")

                            for post_url, comment_text in posts_comments:
                                print(f"    - Post URL: {post_url}")
                                print(f"    - Comment: {comment_text}\n")

                                f.write(f"    - Post URL: {post_url}\n")
                                f.write(f"    - Comment: {comment_text}\n\n")

                            print("")
                            f.write("\n")

                    else:
                        print("[-] No comments found on the followees' posts of the target\n")
                        f.write("[-] No comments found on the followees' posts of the target\n")

                    f.write("==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "ltfollowed":
            play_command()
            print("\n[*] Executing command: ltfollowed...\n")

            output_path = os.path.join("output", f"ltfollowed_{target}.txt")
            os.makedirs("output", exist_ok=True)

            try:
                profile = instaloader.Profile.from_username(L.context, target)
                last_followed_user = None

                followers = profile.get_followers()
                for follower in followers:
                    last_followed_user = follower.username

                with open(output_path, "w", encoding="utf-8") as f:
                    f.write("==================================================================\n")
                    f.write("                         LAST FOLLOWED                            \n")
                    f.write("==================================================================\n\n")

                    if last_followed_user:
                        print("\n[+] Last followed user:", last_followed_user + "\n")
                        f.write(f"[+] Last followed user: {last_followed_user}\n")
                    else:
                        print("\n[-] No followed user found.\n")
                        f.write("[-] No followed user found.\n")

                    f.write("\n==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "ltiked": 
            play_command()
            print("\n[*] Executing command: ltiked...\n")

            output_path = os.path.join("output", f"ltiked_{target}.txt")
            os.makedirs("output", exist_ok=True)

            try:
                profile = instaloader.Profile.from_username(L.context, target)
                last_liked_post_owner = None
                last_liked_post_url = None

                posts = profile.get_posts()

                for post in posts:
                    time.sleep(1)
                    likes = list(post.get_likes())
                    if likes:
                        last_liked_post_owner = likes[-1].username
                        last_liked_post_url = "https://www.instagram.com/p/" + post.shortcode
                        break

                with open(output_path, "w", encoding="utf-8") as f:
                    f.write("==================================================================\n")
                    f.write("                     LAST LIKED POST OWNER                        \n")
                    f.write("==================================================================\n\n")

                    if last_liked_post_owner:
                        print("[+] Last liked post owner:", last_liked_post_owner)
                        print("[+] Last liked post URL:", last_liked_post_url + "\n")
                        f.write(f"[+] Last liked post owner: {last_liked_post_owner}\n")
                        f.write(f"[+] Last liked post URL: {last_liked_post_url}\n\n")
                    else:
                        print("\n[-] No liked post found.\n")
                        f.write("[-] No liked post found.\n")

                    f.write("==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "tunfollowers":
            play_command()
            print("\n[*] Executing command: tunfollowers...\n")

            output_path = os.path.join("output", f"tunfollowers_{target}.txt")
            os.makedirs("output", exist_ok=True)

            try:
                target_profile = instaloader.Profile.from_username(L.context, target)
                target_following = set(target_profile.get_followees())
                target_followers = set(target_profile.get_followers())

                following_back = target_following & target_followers
                not_following_back = target_following - target_followers

                with open(output_path, "w", encoding="utf-8") as f:
                    f.write("==================================================================\n")
                    f.write("                      FOLLOW BACK STATUS                          \n")
                    f.write("==================================================================\n\n")

                    f.write("[+] USERS WHO FOLLOW TARGET BACK:\n")
                    for user in following_back:
                        print(user.username)
                        f.write(f"{user.username}\n")

                    f.write("\n[+] USERS WHO **DO NOT** FOLLOW TARGET BACK:\n")
                    for user in not_following_back:
                        print(user.username)
                        f.write(f"{user.username}\n")

                    f.write("\n==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "tdontlikers":
            play_command()
            print("\n[*] Executing command: tdontlikers...\n")

            output_path = os.path.join("output", f"tdontlikers_{target}.txt")
            os.makedirs("output", exist_ok=True)

            try:
                profile = instaloader.Profile.from_username(L.context, target)

                likes = set()
                for post in profile.get_posts():
                    likes |= set(post.get_likes())

                followers = set(profile.get_followers())

                ghosts = followers - likes

                with open(output_path, "w", encoding="utf-8") as f:
                    f.write("==================================================================\n")
                    f.write("                 USERS WHO DON'T LIKE TARGET                      \n")
                    f.write("==================================================================\n\n")

                    for ghost in ghosts:
                        print(ghost.username)
                        f.write(ghost.username + "\n")

                    f.write("==================================================================\n")

            except Exception as e:
                print(f"[!] Error: {e}\n")

        elif command == "route":
            play_command()
            print("\n================================================================== ")
            print("                              ROUTE                               ")
            print("==================================================================\n")
            arrow_pos = 0 
            target_len = len(target) 

            while arrow_pos < target_len: 
                sys.stdout.write(f"\r[*] {username} {'=' * arrow_pos}> {' ' * (target_len - arrow_pos)} [*] {target}")
                sys.stdout.flush()
                arrow_pos += 1 
                time.sleep(0.5)
            print("\n[+] Routing complate\n") 
        
        elif command == "manual":
            play_command()
            print("\n[*] Getting information...")
            time.sleep(1)
            print("\n=====================================================================")
            print("  INFO            DESCRIPTION                                        ")
            print("=====================================================================\n")
            print("- version:        v2.0                                               ")        
            print("- Module:         Instaloader PyPI Instagram Api                     ")
            print("- coder:          Anezatra Katedram                                  ")
            print("- platform:       {}\n".format(platform.system()))                                  
        
        elif command == "sessions":
            play_command()
            print("\n=====================================================================")
            print("  TARGET                			INFORMATION                           ")
            print("=====================================================================\n")
            print(f"[*] {target}       Connection progress {current_time}          " + "\n")
        
        elif command == "reconnect":
            play_command()
            try:
                print("\n[*] Reconnecting https://instagram.com/" + target + "/...")
                profile = instaloader.Profile.from_username(L.context, target)
                print("[*] Command stager progress...")
                time.sleep(2)
                print("[+] Reconnected successfully: " + target +"\n")
            except:
                print("[-] Reconnected failure: failed to connect to target")
                print("[-] Please reboot the program or check your internet\n")

        elif command == "disconnect":
            play_command()
            print("\n[*] disconnecting to target...")
            time.sleep(1)
            print(f"[-] Command {shell_num} sessions closed: user exit")
            print("[-] Connection closed\n") 
            os_shell()
        
        elif command == "execute":
            play_command()
            exec = input("\n[*] Execute: ")
            os.system(exec)
        
        elif command == "target":
            target = input("\n[*] New Target username: ")
            reaction(target, username, L)

        elif command == "check":
            play_command()
            print("\n[*] Executing command: check...\n")
            time.sleep(1)
            print("[*] Checking connection stability...")
            profile = instaloader.Profile.from_username(L.context, target)
            if not profile.followed_by_viewer and profile.is_private:
                print("[-] Connection is not stable")
                print("[!] Please sending request\n")
            elif not profile.followed_by_viewer:
                print("\n[+] Connection stability")
                print("[-] You are not following this account\n")
            else:
                print("\n[+] Connection stability")
                print("[+] You are already following this account.\n")
        
        elif command == "clear":
                play_command()
                os.system("clear") 

        elif command == "leave" or command == "exit":
            sys.exit() 

def shell():
   
            
        print("\n=================================================================== ")
        print("                        PLEASE ENTER CREDENTIALS                      ")     
        print("===================================================================   ")
        username = input("\n[*] Username: ")
        password = getpass("[*] Password: ")
        time.sleep
        try:
            print("[*] Trying to login...")
            L = instaloader.Instaloader()
            L.context.login(username, password)
            sessionid = get_session_id(username, password)
            if sessionid is None:
                print("\n[!] Session ID could not be retrieved, please enter manually:")
                sessionid = input(f"\ninstasploit({Fore.RED}sessionid{Style.RESET_ALL})> ").strip()
            print(f"[+] Sessionid is being used: {sessionid}")
            L.context._session.cookies.set("sessionid", sessionid)
            print("\n[+] Logged as: " + username + " Method: Instaloader [SUCCESS]")

        except instaloader.exceptions.BadCredentialsException:
            print("\n[-] Not Logged as: " + username + " Method: Instaloader [ERROR]")
            print("[-] Please restart the program or check your password.\n")
            play_alert_sound()
            time.sleep(10)
            os_shell()
                
        except Exception:
                
            print("")
            print(f"{Fore.RED + Back.WHITE}SYSTEM CRITICAL{Style.RESET_ALL}")
            print("\n[-] Not Logged as: " + username + " Method: Instaloader [ERROR]")
            print("[-] Please check your username or password.\n")
            play_alert_sound()
            time.sleep(10)
            os_shell()

        target = input("\n[*] Target username: ")
        reaction(target, username, L)
            
def main():
 
  import textwrap

  if platform.system() == "Windows":
    os.system("cls")
  elif platform.system() == "Linux":
    os.system("clear")
  play_start_sound()
  banner = textwrap.dedent(f"""

   [::] All requirements installed

    |
    |         GENESSIS V4     
    |                            
 _____ __   _ _______ _______ _______ _______  _____          _____  _____ _______
   |   | \  | |______    |    |_____| |______ |_____] |      |     |   |      |   
 __|__ |  \_| ______|    |    |     | ______| |       |_____ |_____| __|__    |  
                                                                   
    |                                                                    v4.0.0
    |___ Code name : Anezatra ___|                               
    |                            |                                  
    |___ Version   : 4.0.0 v ____|                               ⠀⣀⣤⣶⠾⠿⠿⠿⠿⢶⣦⣤⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀
    |                            |   A N E Z A T R A 𓂀        ⠀⣤⠾⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⠛⠻⠷⣶⣤⣤⣤⣀⣀⣀⣀⣀⠀⠀      
    \___ Modules   : 31 Load ____|______________________/      ⠀⠀ ⠀⠀⢀⣀⣀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠉⠉⠉⠀⠀
⠀⠀                                                               ⠀⣠⡾⢛⣽⣿⣿⣏⠙⠛⠻⠷⣦⣤⣀⡀⠀⠀⠀⠀⠀              ⠀⠀⠀
                                                                ⢠⣾⣋⡀⢸⣿⣿⣿⣿⠀⠀⢀⣀⣤⣽⡿⠿⠛⠿⠿⠷⠾⠿⠿⠛⠋⠀⠀
                            STATUS: **ONLINE**                  ⠻⠛⠛⠻⣶⣽⣿⣿⣿⡶⠿⠛⠋⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                                      ⣠⣿⡏⠻⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣶⠶⢶⣤⠀⠀⠀       
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                                      ⢹⣯⠁⠀⠈⠛⢷⣤⡀⠀⠀⠀⠀⠀⠀⠀⠸⠧⠀⠀⢹⡇⠀⠀⠀
                                                                    ⠈⣿⠀⠀⠀⠀ ⠉⠻⠷⣦⣤⣤⣀⣀⣀⣀⣠⣤⡶⠟⠀⠀
                                                                     ⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀ 
                                   
                                                                        I Love Egypt
{Fore.RED + Back.WHITE}INSTASPLOIT GENESSIS V4.0.0 DEV{Style.RESET_ALL}            

he use of this tool is legal; however, any encouragement or promotion 
of its illegal use, as well as unauthorized copying, distribution, or 
reproduction, is strictly prohibited and may result in criminal liability. 
Users are responsible for ensuring that theycomply with all applicable 
laws and regulations when using this tool. This tool is licensed under 
the GNU General Public License (GPL), which allows for free usage, 
modification, and redistribution under specific conditions.

-------------------------------------------

Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>

{Fore.RED + Back.WHITE}SYSTEM ALL COMMANDS{Style.RESET_ALL} 

- Type 'commands' list all commands
- Type 'sessions' list all sessions
- Type 'connect' connecting to target
- Type 'manual' view program all information 
- Type 'reboot' program reboot and clear all data
- Type 'leave' Log out by typing leave or exit  
- Type 'about' view contact information
  """)
  
  print(banner)
  os_shell()
                  	        
main()
