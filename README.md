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
> Within the app, you will be provided with a tutorial if it detects that you are a new user, however if you need help after that you can use the commands ```tutorial``` or ```help``` to recieve more info at anytime. If you still need assistance, please email me to let me know what could be improved at waldronryan88@gmail.com, and reference the table below:

Table preface: all month options use only the first three letters of each month, and there are certain syntax shortcuts outlined in the application's help menu


| command | format| usage | example|
|-|-|-|-|
|log| log < habit > <  > < day >| used to log a habit |log run dec 9 |
|remove| remove < habit > < month > < day > | used to remove a logged habit| remove run jun 16 |
|sum|sum < month OR year >| used to view a summary of the entered time period| sum 2026 OR sum aug |