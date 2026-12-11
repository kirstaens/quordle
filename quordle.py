'''
Maria Kirsten Chin A. Sy
G-1L
This code creates a Quordle game program based off the New York Times spinoff of Wordle with the same name. It implements 16 functions to provide
the game its functionality, ANSI color codes to design the interface, os, time, and random modules to reuse useful code, and files import to support
leaderboard saves. It primarily depends on list, string, and dictionary manipulation to present its function.
'''

import random
import time

# Centering text using the os module code from: https://medium.com/@bill.a.brown90/cli-formatting-center-text-in-terminal-6d476cf7d148
import os
terminalSize = os.get_terminal_size()
terminalWidth = terminalSize.columns

# Color codes from: https://gist.github.com/rene-d/9e584a7dd2935d0f461904b9f2950007
red = "\033[0;31m"
lightRed = "\033[1;31m"
yellow = "\033[93m"
yellowBg = "\x1b[30;43m"
green = "\033[1;32m"
greenBg = "\x1b[30;42m"
cyan = "\033[0;36m"
lightCyan = "\033[1;36m"
blue = "\033[0;34m"
lightBlue = "\033[1;34m"
purple = "\033[0;35m"
lightPurple = "\033[1;35m"
gray = "\033[90m"
grayBg = "\x1b[30;100m"
lightGrayBg = "\033[30;47m"
bold = "\033[1m"
italic = "\033[3m"
underline = "\033[4m"
reset = "\033[0m"

wordBank = []
guessList = []
leaderboard = []
sortedLeaderboard = {}

def centerColoredText(text):  
	global terminalWidth
	i = 0
	visibleText = ""
	while i < len(text):
		if text[i] == '\033': # Finds start of ANSI code
            # Skips until the end of ANSI code (m)
			while i < len(text) and text[i] != 'm':
				i += 1
			i += 1 # Skips m as well
		else: # Finds visible text
			visibleText += text[i]
			i += 1
	padding = (terminalWidth - len(visibleText)) // 2
	centeredText = " " * padding + text
	return centeredText

# Prints game menu
def menu():
	print("\n")
	quordle3 = "║        " + green + "██████" + reset + yellow + "    █████  █████" + reset + gray + "     ███████" + reset + green + "    ███████████" + reset + yellow + "   ██████████" + reset + green + "   █████" + reset + gray + "       ██████████" + reset + "   ║"
	quordle4 = "║      " + green + "███▒▒▒▒███" + reset + yellow + " ▒▒███  ▒▒███" + reset + gray + "   ███▒▒▒▒▒███" + reset + green + " ▒▒███▒▒▒▒▒███" + reset + yellow + " ▒▒███▒▒▒▒███" + reset + green + " ▒▒███" + reset + gray + "       ▒▒███▒▒▒▒▒█" + reset + "    ║"
	quordle5 = "║     " + green + "███    ▒▒███" + reset + yellow + " ▒███   ▒███" + reset + gray + "  ███     ▒▒███" + reset + green + " ▒███    ▒███" + reset + yellow + "  ▒███   ▒▒███" + reset + green + " ▒███" + reset + gray + "        ▒███  █ ▒" + reset + "     ║"
	quordle6 = "║    " + green + "▒███     ▒███" + reset + yellow + " ▒███   ▒███" + reset + gray + " ▒███      ▒███" + reset + green + " ▒██████████" + reset + yellow + "   ▒███    ▒███" + reset + green + " ▒███" + reset + gray + "        ▒██████" + reset + "       ║"
	quordle7 = "║    " + green + "▒███   ██▒███" + reset + yellow + " ▒███   ▒███" + reset + gray + " ▒███      ▒███" + reset + green + " ▒███▒▒▒▒▒███" + reset + yellow + "  ▒███    ▒███" + reset + green + " ▒███" + reset + gray + "        ▒███▒▒█" + reset + "       ║"
	quordle8 = "║    " + green + "▒▒███ ▒▒████" + reset + yellow + "  ▒███   ▒███" + reset + gray + " ▒▒███     ███" + reset + green + "  ▒███    ▒███" + reset + yellow + "  ▒███    ███" + reset + green + "  ▒███      █" + reset + gray + " ▒███ ▒   █" + reset + "    ║"
	quordle9 = "║     " + green + "▒▒▒██████▒██" + reset + yellow + " ▒▒████████" + reset + gray + "   ▒▒▒███████▒" + reset + green + "  ▒█████   █████" + reset + yellow + "▒██████████" + reset + green + "  ▒███████████" + reset + gray + "▒██████████" + reset + "    ║"
	quordle10 = "║        " + green + "▒▒▒▒▒▒ ▒▒" + reset + yellow + "   ▒▒▒▒▒▒▒▒" + reset + gray + "      ▒▒▒▒▒▒▒" + reset + green + "    ▒▒▒▒▒   ▒▒▒▒▒" + reset + yellow + " ▒▒▒▒▒▒▒▒▒▒" + reset + green + "   ▒▒▒▒▒▒▒▒▒▒▒" + reset + gray + " ▒▒▒▒▒▒▒▒▒▒" + reset + "    ║"
	play = lightGrayBg + "[1]" + reset + " Play Quordle!"
	checkWB = lightGrayBg + "[2]" + reset + " Check Word Bank"
	seeLB = lightGrayBg + "[3]" + reset + " See Leaderboard"
	exit = lightGrayBg + "[0]" + reset + " Exit"
	print("╔══════════════════════════════════════════════════════════════════════════════════════════════════╗".center(terminalWidth))
	print("║                                                                                                  ║".center(terminalWidth))
	print(centerColoredText(quordle3))
	print(centerColoredText(quordle4))
	print(centerColoredText(quordle5))
	print(centerColoredText(quordle6))  
	print(centerColoredText(quordle7))
	print(centerColoredText(quordle8))
	print(centerColoredText(quordle9))
	print(centerColoredText(quordle10))
	print("║                                                                                                  ║".center(terminalWidth))
	print("╚══════════════════════════════════════════════════════════════════════════════════════════════════╝".center(terminalWidth))                                                                                      
	print("\n")
	print(centerColoredText(play))
	print(centerColoredText(checkWB))
	print(centerColoredText(seeLB))
	print(centerColoredText(exit))
	print("\n")
	choice = int(input("➤   Enter choice: "))
	return choice # Returns user game menu choice

# Loads word bank
def loadWordBank():
	file = open("word_bank.txt")
	for line in file:
		wordBank.append(line.strip())
	return

# Prints word bank  
def checkWordBank():
	print("\n")
	wb1 = lightBlue + "▄▄      ▄▄                       ▄▄     ▄▄▄▄▄▄                     ▄▄      " + reset
	wb2 = lightBlue + "██      ██                       ██     ██▀▀▀▀██                   ██      " + reset
	wb3 = lightBlue + "▀█▄ ██ ▄█▀ ▄████▄  ██▄████  ▄███▄██     ██    ██  ▄█████▄ ██▄████▄ ██ ▄██▀ " + reset
	wb4 = lightBlue + " ██ ██ ██ ██▀  ▀██ ██▀     ██▀  ▀██     ███████   ▀ ▄▄▄██ ██▀   ██ ██▄██   " + reset
	wb5 = blue + " ███▀▀███ ██    ██ ██      ██    ██     ██    ██ ▄██▀▀▀██ ██    ██ ██▀██▄  " + reset
	wb6 = blue + " ███  ███ ▀██▄▄██▀ ██      ▀██▄▄███     ██▄▄▄▄██ ██▄▄▄███ ██    ██ ██  ▀█▄ " + reset
	wb7 = blue + " ▀▀▀  ▀▀▀   ▀▀▀▀   ▀▀        ▀▀▀ ▀▀     ▀▀▀▀▀▀▀   ▀▀▀▀ ▀▀ ▀▀    ▀▀ ▀▀   ▀▀▀" + reset
	print(centerColoredText(wb1))
	print(centerColoredText(wb2))
	print(centerColoredText(wb3))
	print(centerColoredText(wb4))
	print(centerColoredText(wb5))
	print(centerColoredText(wb6))
	print(centerColoredText(wb7))
	print("\n")
	wordBank.sort()
	length = len(wordBank)//5
	board1 = wordBank[0:length]
	board2 = wordBank[length:2*length+1]
	board3 = wordBank[2*length:3*length+1]
	board4 = wordBank[3*length:4*length+1]
	board5 = wordBank[4*length:]
	for i in range(length):
		line = board1[i] + "       " + board2[i] + "       " + board3[i] + "       " + board4[i] + "       " + board5[i]
		print(line.center(terminalWidth))
	print("\n")
	menu = lightGrayBg + "[0]" + reset + " Main Menu"
	print(centerColoredText(menu))
	print("\n")
	choice = int(input("➤   Enter choice: "))
	while True:
		if choice == 0: # Checks choice is 1
			return
		else: # Repeatedly asks user for choice until a valid choice is encountered
			while choice != 0:
				print(red + italic + "Invalid choice! Try again.\n" + reset)
				choice = int(input("➤   Enter choice: "))

# Checks if guess is a valid guess
def validateGuess(guess, counter):
	validGuess = False
	while True:
		# Checks if guess length is equal to 5
		if len(guess) != 5:
			warning = "Your guess must be 5 letters. Try again.\n"
		# Checks if guess is in the word bank
		elif guess not in wordBank:
			warning = "Your guess is not in the word bank. Try another.\n"
		# Checks if guess has been guessed before
		elif guess in guessList:
			warning = "You guessed this word already! Try again.\n"
		else:
			guessList.append(guess)
			return guess
		# Prints warning when guess isn't valid
		print(red + italic + warning + reset)
		guess = input("➤   Enter guess: ").lower()

# Checks how similar the user guess is to the word to guess
def checkGuess(word, guess):
	guess_ = guess.upper()
	word_ = word.upper()
	output = ""
	for i in range(len(guess_)):
		char = guess_[i]
		if char == word_[i]: 
			output += greenBg + char + " " + reset
		elif char in word_:
			output += yellowBg + char + " " + reset
		else:
			output += grayBg + char + " " + reset
	return output.strip()

# Saves the leaderboard in a text file
def saveLeaderboard():
	file = open("leaderboard.dat", "w")
	# Creates a string in the form of: Name|Score1|Score2|Score3|Score4|TotalScore|ElapsedTime
	for name, record in sortedLeaderboard.items():
		line = name + "|" # Adds name to the string
		for score in record[0]: # Accesses the inner score list and adds every item in it to the string
			line += str(score) + "|"
		line += str(record[1]) + "|" + str(record[2]) + "\n" # Adds total score and elapsed time to the string
		file.write(line) # Writes the string into the text file 
	return

def sortLeaderboard():
	# Clears the sortedLeaderboard dictionary to prevent repeating records
	sortedLeaderboard.clear()

	# Sorts the leaderboard using selection sort
	for i in range(len(leaderboard)):
		posOfMin = i
		for j in range(i+1, len(leaderboard)):
			# Finds the minimum value by comparing total scores
			if leaderboard[posOfMin][2] > leaderboard[j][2]:
				posOfMin = j
			# If the minimum is equal to the current item, compares elapsed time instead
			elif leaderboard[posOfMin][2] == leaderboard[j][2]:
				if leaderboard[posOfMin][3] > leaderboard[j][3]:
					posOfMin = j

			# Swaps
			leaderboard[i], leaderboard[posOfMin] = leaderboard[posOfMin], leaderboard[i]

	# Creates a dictionary with name as key, and list of scores, total score, and elapsed time as values
	for entry in leaderboard:
		sortedLeaderboard[entry[0]] = entry[1:]

	# Saves the current leaderboard in a text file
	saveLeaderboard()
	return

# Generates a leaderboard entry
def leaderboardEntry(name, numGuesses, elapsedTime):
	sortedScore = sorted(numGuesses)
	totalScore = 0
	for score in sortedScore:
		totalScore += score
	# Creates a list sessionRecord in the form of[Name,[Score1,Score2,Score3,Score4],TotalScore,ElapsedTime]
	sessionRecord = [name, sortedScore, totalScore, elapsedTime]
	leaderboard.append(sessionRecord)
	# Sorts the leaderboard
	sortLeaderboard()
	return 

# Loads leaderboard
def loadLeaderboard():
	file = open("leaderboard.dat")
	for line in file:
		temp = line.strip().split("|") # Creates a list containing all the data from the file separated by "|"
		# Creates a list of scores
		scoreList_ = [] 
		for i in range(1,5): 
			scoreList_.append(int(temp[i]))
		# Generates a leaderboard entry
		leaderboardEntry(temp[0],scoreList_,float(temp[6]))
	return 

# Prints the leaderboard
def checkLeaderboard():
	print("\n")
	lb1 = lightPurple + "▄▄                               ▄▄                  ▄▄                                       ▄▄" + reset
	lb2 = lightPurple + "██                               ██                  ██                                       ██" + reset
	lb3 = lightPurple + "██        ▄████▄   ▄█████▄  ▄███▄██  ▄████▄  ██▄████ ██▄███▄   ▄████▄   ▄█████▄ ██▄████  ▄███▄██" + reset
	lb4 = lightPurple + "██       ██▄▄▄▄██  ▀ ▄▄▄██ ██▀  ▀██ ██▄▄▄▄██ ██▀     ██▀  ▀██ ██▀  ▀██  ▀ ▄▄▄██ ██▀     ██▀  ▀██" + reset
	lb5 = purple + "██       ██▀▀▀▀▀▀ ▄██▀▀▀██ ██    ██ ██▀▀▀▀▀▀ ██      ██    ██ ██    ██ ▄██▀▀▀██ ██      ██    ██" + reset
	lb6 = purple + "██▄▄▄▄▄▄ ▀██▄▄▄▄█ ██▄▄▄███ ▀██▄▄███ ▀██▄▄▄▄█ ██      ███▄▄██▀ ▀██▄▄██▀ ██▄▄▄███ ██      ▀██▄▄███" + reset
	lb7 = purple + "▀▀▀▀▀▀▀▀   ▀▀▀▀▀   ▀▀▀▀ ▀▀   ▀▀▀ ▀▀   ▀▀▀▀▀  ▀▀      ▀▀ ▀▀▀     ▀▀▀▀    ▀▀▀▀ ▀▀ ▀▀        ▀▀▀ ▀▀" + reset
	print(centerColoredText(lb1))
	print(centerColoredText(lb2))
	print(centerColoredText(lb3))
	print(centerColoredText(lb4))
	print(centerColoredText(lb5))
	print(centerColoredText(lb6))
	print(centerColoredText(lb7))
	print("\n")
	print("+────────+─────────────────+───────────+───────────+".center(terminalWidth))
	print("|  RANK  |      NAME       |  GUESSES  |  TIME (s) |".center(terminalWidth))
	print("+────────+─────────────────+───────────+───────────+".center(terminalWidth))
	i = 1
	for key, value in sortedLeaderboard.items():
		if i < 6:
			fRank = "   " + str(i) + " " * (5-len(str(i)))
			fKey = "|  " + key + " " * (15-len(key))
			fGuess = "|  " + str(value[0][0])  + " " + str(value[0][1]) + " " + str(value[0][2]) + " " + str(value[0][3]) + "  "
			fTime = "|   " + str(value[2]) + " " * (8-len(str(value[2])))
			if i == 1:
				line = "|" + yellowBg + fRank + fKey + fGuess + fTime + reset + "|"
			elif i == 2:
				line = "|" + lightGrayBg + fRank + fKey + fGuess + fTime + reset + "|"
			elif i == 3:
				line = "|" + grayBg + fRank + fKey + fGuess + fTime + reset + "|"
			else:
				line = "|" + fRank + fKey + fGuess + fTime + "|"
			if i < 4:
				print(centerColoredText(line))
			else:
				print(line.center(terminalWidth))
			print("+────────+─────────────────+───────────+───────────+".center(terminalWidth))
			i += 1
		else:
			break
	print("\n")
	menu = lightGrayBg + "[0]" + reset + " Main Menu"
	print(centerColoredText(menu))
	print("\n")
	choice = int(input("➤   Enter choice: "))
	while True:
		if choice == 0: # Checks choice is 1
			return
		else: # Repeatedly asks user for choice until a valid choice is encountered
			while choice != 0:
				print(red + italic + "Invalid choice! Try again\n" + reset)
				choice = int(input("➤   Enter choice: "))
	return

# Prints rules before game begins
def rules():
	print("\n")
	play1 = lightCyan + "▄▄▄▄▄ ▄▄                 ▄▄▄▄                       █ ▀█      " + reset
	play2 = lightCyan + "█   ▀█ █  ▄▄▄  ▄   ▄    ▄▀  ▀▄ ▄   ▄  ▄▄▄  ▄ ▄   ▄▄▄█  █  ▄▄▄ " + reset
	play3 =  cyan + "█▄▄▄█▀ █ ▀   █ ▀▄ ▄▀    █    █ █   █ █▀ ▀█ █▀ ▀ █▀ ▀█  █ █   █" + reset
	play4 = cyan + "█      █ ▄▀▀▀█  █▄█     █    █ █   █ █   █ █    █   █  █ █▀▀▀▀" + reset
	play5 = blue + "█      █ ▀▄▄▀█   █      ▀█▄▄█▀ ▀▄▄▀█ ▀█▄█▀ █    ▀█▄██  █ ▀█▄▄▀" + reset
	play6 =  blue + "               ▄▀          █                                  " + reset
	green = greenBg + "Green" + reset + ": correct letter and position"
	yellow = yellowBg + "Yellow" + reset + ": correct letter but wrong position"
	gray = grayBg + "Gray" + reset + ": incorrect letter"
	print(centerColoredText(play1))
	print(centerColoredText(play2))
	print(centerColoredText(play3))
	print(centerColoredText(play4))
	print(centerColoredText(play5))
	print(centerColoredText(play6))
	print("\n")
	print("What is your name?".center(terminalWidth))
	name = input("➤   Enter name: ")
	greeting = "Hi, " + bold + underline + name + reset + "!"
	print("\n")
	print("═══════════════════════════════════════════════".center(terminalWidth))
	print("\n")
	print("[Rules]".center(terminalWidth))
	print("\n")
	print(centerColoredText(greeting))
	print("\n")
	print("You have 9 guesses to find all four words.".center(terminalWidth))
	print("Each guess is a 5-letter word from the word bank.".center(terminalWidth))
	print("\n")
	print(centerColoredText(green))
	print(centerColoredText(yellow))
	print(centerColoredText(gray))
	print("\n")
	print("═══════════════════════════════════════════════".center(terminalWidth))
	print("\n")
	return name

def evaluateChoice (choice):
	while True:
		if choice == 1: # Checks leaderboard if choice is 1
			return checkLeaderboard()
		elif choice == 2:
			return playQuordle()
		elif choice == 0: # Returns to main program if choice is 0
			return main()
		else: # Repeatedly asks user for choice until a valid choice is encountered
			print(red + italic + "Invalid choice! Try again.\n" + reset)
			choice = int(input("➤   Enter choice: "))

# Prints text if player wins
def printIfWin (counter):
	trophy1 = yellow + " ██░█████████░██ " + reset
	trophy2 = yellow + "█  █░   █    █  █" + reset
	trophy3 = yellow + "█░ █░ ▒███▒  █ ░█" + reset
	trophy4 = yellow + " ███░  ▒ ▒   ███ " + reset
	trophy5 = yellow + "   ▓█       █▓   " + reset
	trophy6 = yellow + "     █▓   ▓█     " + reset
	trophy7 = yellow + "       █▒█       " + reset
	trophy8 = yellow + "      ▓▓ ▓▓      " + reset
	trophy9 = yellow + "   ▓█▒     ▒█▓   " + reset
	trophy10 = yellow + "   ▒█████████▓   " + reset    		                                                        
	win1 = green + "▄   ▄              ▄     ▄  ▀       ▄" + reset
	win2 = green + "▀▄ ▄▀ ▄▄▄  ▄   ▄   █  █  █ ▄▄  ▄ ▄▄ █" + reset
	win3 = green + " ▀█▀ █▀ ▀█ █   █   █ █▀█ █  █  █▀ █ █" + reset
	win4 = green + "  █  █   █ █   █   █ █ █ █  █  █  █ ▀" + reset
	win5 = green + "  █  ▀█▄█▀ ▀▄▄▀█   ▀█▀ ▀█▀ ▄█▄ █  █ █" + reset
	print(centerColoredText(trophy1))
	print(centerColoredText(trophy2))
	print(centerColoredText(trophy3))
	print(centerColoredText(trophy4))
	print(centerColoredText(trophy5))
	print(centerColoredText(trophy6))
	print(centerColoredText(trophy7))
	print(centerColoredText(trophy8))
	print(centerColoredText(trophy9))
	print(centerColoredText(trophy10))
	print("\n")	
	print(centerColoredText(win1))
	print(centerColoredText(win2))
	print(centerColoredText(win3))
	print(centerColoredText(win4))
	print(centerColoredText(win5))
	print("\n")                                         
	print("Congratulations!".center(terminalWidth))
	guessesAmt = "You solved all 4 words in " + str(counter-1) + " guesses!"
	print(guessesAmt.center(terminalWidth))
	print("\n")
	print("You qualified for the leaderboard.".center(terminalWidth))
	seeLB = lightGrayBg + "[1]" + reset + " See Leaderboard"
	playA = lightGrayBg + "[2]" + reset + " Play Again"
	menu = lightGrayBg + "[0]" + reset + " Main Menu"
	print(centerColoredText(seeLB))
	print(centerColoredText(playA))
	print(centerColoredText(menu))
	print("\n")

# Prints text if player loses
def printIfLose ():
	lose1 = lightRed + "▄   ▄              ▄                       " + reset
	lose2 = lightRed + "▀▄ ▄▀ ▄▄▄  ▄   ▄   █     ▄▄▄   ▄▄▄   ▄▄▄   " + reset
	lose3 = lightRed + " ▀█▀ █▀ ▀█ █   █   █    █▀ ▀█ █   ▀ █▀  █  " + reset
	lose4 = lightRed + "  █  █   █ █   █   █    █   █  ▀▀▀▄ █▀▀▀▀  " + reset
	lose5 = lightRed + "  █  ▀█▄█▀ ▀▄▄▀█   █▄▄▄ ▀█▄█▀ ▀▄▄▄▀ ▀█▄▄▀ █" + reset
	print(centerColoredText(lose1))
	print(centerColoredText(lose2))
	print(centerColoredText(lose3))
	print(centerColoredText(lose4))
	print(centerColoredText(lose5))
	print("\n")                                         
	print("Oh no!".center(terminalWidth))
	print("You failed to solve all 4 boards.".center(terminalWidth))
	print("\n")	
	print("You did not qualify for the leaderboard.".center(terminalWidth))
	seeLB = lightGrayBg + "[1]" + reset + " See Leaderboard"
	playA = lightGrayBg + "[2]" + reset + " Play Again"
	menu = lightGrayBg + "[0]" + reset + " Main Menu"
	print(centerColoredText(seeLB))
	print(centerColoredText(playA))
	print(centerColoredText(menu))
	print("\n")
	
def playQuordle():
	name = rules()

	toGuess = random.sample(wordBank, k=4) # Generates 4 random words from the word bank for the user to guess
	guessList.clear() # Clears the guess list to prevent repetition
	resultList = [[],[],[],[]] # List containing list of results for each board
	lastGuessList = ["","","",""] # List containing last guess for each board
	numGuesses = [9,9,9,9] # List of number of guesses it took for the player to guess the word for each board

	startTime = time.perf_counter() # Starts the timer for user playtime
	
	for counter in range(1,10): # Loops the game until a maximum of 9 guesses from the player
		if lastGuessList != toGuess: 
			'''
			STILL PLAYING (Still has guesses left but last guesses =/= words to guess)
			'''
			guessCounter = "[Guess " + str(counter) + "/9]"
			print(guessCounter.center(terminalWidth))
			initialGuess = input("➤   Enter guess: ").lower()
			guess = validateGuess(initialGuess, counter)
			for i in range(len(toGuess)):
				if lastGuessList[i] == "":
					resultList[i].append(checkGuess(toGuess[i], guess))
					if guess == toGuess[i]:
						numGuesses[i] = counter
						lastGuessList[i] = guess
				else:
					blank = " " * 10
					resultList[i].append(blank)
				
			# Prints the current board
			print("+────────────+────────────+────────────+────────────+".center(terminalWidth))
			print("|  Board  1  |  Board  2  ⏐  Board  3  ⏐  Board  4  |".center(terminalWidth))
			print("+────────────+────────────+────────────+────────────+".center(terminalWidth))
			for j in range(len(resultList[0])):
				result = "| " + resultList[0][j] + " ⏐ " + resultList[1][j] + " ⏐ " + resultList[2][j] + " ⏐ " + resultList[3][j] + " |"
				print(centerColoredText(result))
			print("+────────────+────────────+────────────+────────────+".center(terminalWidth))
			print("\n")
		else:
			'''
			WINNING CASE (Player has guessed all the words, last guesses = words to guess)
			'''
			endTime = time.perf_counter() # Ends the timer for playtime
			elapsedTime = round(endTime-startTime, 2) # Calculates playtime
			# Generates a leaderboard entry
			leaderboardEntry(name, numGuesses, elapsedTime)
			printIfWin(counter)
			choice = int(input("➤   Enter choice: "))
			return evaluateChoice(choice)
	'''
	LOSING CASE (Player hasn't guessed all the words and there are no guesses left)
	'''
	printIfLose()
	choice = int(input("➤   Enter choice: "))
	return evaluateChoice(choice)

def main():
	while True:
		choice = menu()

		if choice == 1:
			playQuordle()
		elif choice == 2:
			checkWordBank()
		elif choice == 3:
			checkLeaderboard()
		elif choice == 0:
			break
		else:
			print(red + italic + "Invalid choice! Try again.\n" + reset)

# Loads the wordbank and leaderboard after execution
loadLeaderboard()
loadWordBank() 
main()

'''
REFERENCES:
* OS Module: https://medium.com/@bill.a.brown90/cli-formatting-center-text-in-terminal-6d476cf7d148
* ANSI Text Generator: https://patorjk.com/software/taag/
* ANSI Art Generator: https://www.asciiart.eu/text-to-ascii-art
* ANSI Color Codes: https://gist.github.com/rene-d/9e584a7dd2935d0f461904b9f2950007
* How to Use ANSI Color Codes: https://youtube.com/shorts/pQKNrkUdYlM?si=fP7XGPbM8tNsj4TJ
* How to Record Elapsed Time: https://youtu.be/FblABqaKz_U?si=g3h1F4VouJWOzpvO
'''    