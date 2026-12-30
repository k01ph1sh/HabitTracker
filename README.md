# Habit Tracker
&emsp; This habit tracker is a small, terminal based tool meant to replace bloated productivity apps.

### Features

 - **Calendar** - allows you to log a habit on any day of the year.
 - **Scoring** - allows you to assign a score to any habit.
 - **Summaries** - lists how many times you did each habit over a month or year and returns your total score.
 - **To-do Lists** - a daily list that allows you to add new task, or schedule future repeating or one-time tasks.

### Installation

## Windows
>go to the [releases page](https://github.com/k01ph1sh/HabitTracker/releases) and download the most recent habit-tracker-windows.exe file, then place it in your desire location, and execute it after clicking past windows defender.

 ## Linux

 >go to to the [releases page](https://github.com/k01ph1sh/HabitTracker/releases) and download the most recent habit-tracker-linux file, then open the download's location in the terminal and run:
```
$ unzip habit-tracker-linux
$ cd habit_tracker
$ chmod u+x habit-tracker-linux
$ ./
```
> from there you can create a custom executable shortcut or use the below command to open it using ```habit-tracker-linux``` from the terminal at anytime
```
sudo mv habit-tracker-linux /usr/local/bin/
```

## Mac-os
 >go to to the [releases page](https://github.com/k01ph1sh/HabitTracker/releases) and download the most recent habit-tracker-macos file, then open the download's location in the terminal and run:
```
$ chmod u+x habit-tracker-macos
$ ./habit-tracker-linux
```
> If those commands fail, try ```xattr -d com.apple.quarantine ./habit-tracker-macos``` to

> from there you can create a custom executable shortcut or move it to your home directory to open it using ```./habit-tracker-macos``` from the terminal at anytime

```
$ chmod u+x habit-tracker-linux
$ ./habit-tracker-linux
```

> from there you can create a custom executable shortcut or use the below command to open it using ```habit-tracker-linux``` from the terminal at anytime

### Usage
> Within the app, you will be provided with a tutorial if it detects that you are a new user, however if you need help after that you can use the commands ```tutorial``` or ```help``` to recieve more info at anytime. If you still need assistance, please email me to let me know what could be improved at waldronryan88@gmail.com, and reference the table below:

| command | format| usage | example|
|-|-|-|-|
|log| log < habit > < first 3 letters of the month > < day >| x |log run dec 9 |
|remove| remove < habit > < first 3 letters of the month > < day > | used to remove a logged habit| remove run jun 16 |