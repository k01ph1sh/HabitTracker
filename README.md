# Habit Tracker
&emsp; This habit tracker is a small, terminal based tool meant to replace bloated productivity apps.

### Features

 - **Calendar** - allows you to log a habit on any day of the year.
 - **Scoring** - allows you to assign a score to any habit.
 - **Summaries** - lists how many times you did each habit over a month or year and returns your total score.
 - **To-do Lists** - a daily list that allows you to add new task, or schedule future repeating or one-time tasks.

### Installation

## Windows
>go to the [releases page](https://github.com/k01ph1sh/HabitTracker/releases) and download the most recent habit-tracker-windows.zip file, then place it in your desired location, unzip the file, open the folder and execute habit_tracker.exe after clicking past windows defender. I recommend adding a shortcut to it on the desktop, **do not remove the executable file from the folder, that will break the program as it needs those depencies**

 ## Linux

 >go to to the [releases page](https://github.com/k01ph1sh/HabitTracker/releases) and download the most recent habit-tracker-linux file, then open the download's location in the terminal and run:
```
$ unzip habit-tracker-linux
$ cd habit_tracker
$ chmod +x habit_tracker
$ ./habit-tracker_linux
```
> from there you can now move the unzipped folder to where ever you see fit, create and a custom executable shortcut.

## Mac-os
 >go to to the [releases page](https://github.com/k01ph1sh/HabitTracker/releases) and download the most recent habit-tracker-macos file, then open the download's location in the terminal and run:
```
$ unzip habit-tracker-macos
$ cd habit_tracker
$ chmod +x habit_tracker
$ ./habit_tracker
```
> If those commands fail, try ```xattr -d com.apple.quarantine ./habit-tracker-macos``` to bypass apples built-in protections and rerun the above commands.

> from there you can create a custom executable shortcut on your desktop


> from there you can create a custom executable shortcut or use the below command to open it using ```habit-tracker-linux``` from the terminal at anytime

### Usage
> Within the app, you will be provided with a quick message letting you know to you the help menu or come back here if it detects that you are a new user, however if you need help after that you can use the command ```help``` to recieve more info at anytime. If you still need assistance, please email me to let me know what could be improved at waldronryan88@gmail.com, and reference the table below:

**Table preface**: all month options use only the first three letters of each month, and there are certain syntax shortcuts outlined in the application's help menu that are unlisted here.


| command | format| usage | example|
|-|-|-|-|
|help|help|to view the help menu and get needed info about application|help|
|reset| reset| to fully reset application **WARNING: ALL DATA IS LOST UNRECOVERABLY** | reset | 
|log| log \<habit> \<month> \<day>|to log a habit |log run dec 9 |
|remove| remove \<habit> \<month> \<day> |to remove a logged habit| remove run jun 16 |
|view|view \<month>|to print a month and all of the logged habits for that month| view jan|
|sum|sum \<month OR year>| to view a summary of the entered time period| sum 2026 OR sum aug |
|score|score \<habit> \<score_value> OR score view|to assign or reassign a score value to habit|score study 20|
|score view| score view|to view assigned scores and habits| score view|
|score remove|score remove \<habit>|to delete a habit's assigned score| score remove piano
|to-do add|to-do add \<to-do item>|to add another item to today's to-do list|to-do add dishes|
|to-do remove| to remove \<to-do item>|to remove an item from today's to-so list| to-do remove biology|
to-do view |to-do view OR to-do view schedule| to view todays to-do list OR to view to-do items you have scheduled| to-do view schedule|
|to-do complete| to-do complete \<habit>| to complete a to-do item| to-do complete walk dog|
|to-do uncomplete| to-do uncomplete \<habit> | to uncomplete a previously completed to-do item| to-do uncomplete feed fish|
|to-do schedule| to-do schedule \<habit> |to schedule a future repeating or non-repeating to-do| to-do schedule clean desk|
|save|save|to save all user data|save|