#!/usr/bin/env python3
import json
from pathlib import Path
import datetime
from typing import Final
import subprocess

date_data = datetime.datetime.now()
current_year: str = date_data.strftime("%Y")

data_path = Path(Path.home()/"Habit-Tracker")

try:
    def gen_empty_data(data_type: str) -> dict:
        if data_type == "months":
            months_main ={
                "JAN": [[] for i in range(31)],
                "FEB": [[] for i in range(28)],
                "MAR": [[] for i in range(31)],
                "APR": [[] for i in range(30)],
                "MAY": [[] for i in range(31)],
                "JUN": [[] for i in range(30)],
                "JUL": [[] for i in range(31)],
                "AUG": [[] for i in range(31)],
                "SEP": [[] for i in range(30)],
                "OCT": [[] for i in range(31)],
                "NOV": [[] for i in range(30)],
                "DEC": [[] for i in range(31)]
            }
            return months_main
        if data_type == "score":
            score_data = {

            }
            
            return score_data
    
    def save_data(data: dict, data_type: str) -> None: 
        if data_type == "months":
            with open(habit_data_path, "w") as f:
                json.dump(data, f, indent=4)
            print("saving month data")
        if data_type == "score":
            with open(score_data_path, "w") as f:
                json.dump(data, f, indent=4)
            print("saving Score data")
    
    habit_data_file_name=f"habitData-{current_year}.json"

    score_data_file_name="scoreData.json"
    #checks if there is a currently existing file, if not, creates data and saves it, else opens file
    
    if not data_path.exists():
        Path.mkdir(data_path)

    habit_data_path = Path(data_path / habit_data_file_name)
    score_data_path = Path(data_path / score_data_file_name)

    if not habit_data_path.exists():
        months_main = gen_empty_data("months")
        save_data(months_main, "months")
        print()
    else:
        with open(habit_data_path, "r") as f:
            months_main = json.load(f)    

    if not score_data_path.exists():
        score_data = gen_empty_data("score")
        save_data(score_data, "score")
    else:
        with open(score_data_path, "r") as f:
            score_data=json.load(f)
        
    def print_summary(counts, score):
                habit_list = list(counts.keys())
                print("SUMMARY")
                for habit in habit_list:
                    print(f"You did {habit}: {counts[habit]} times.") 
                print(f"Total Score: {score}")       
    
    #prints help menu
    def print_help():
        print("""
                INFO:\n
                Possible month values: jan, feb, mar, apr, may, jun, jul, aug, sep, oct, nov, dec.\n
                COMMANDS:\n
                view: used to print a specific month; USAGE: view MONTH\n
                log: used to log a habit on a specific day; USAGE: log habit month day; can substitue month day with "today"\n
                remove: used to remove a habit from a specific day; USAGE: remove habit month day; can substitute month day with "today" to use the current date\n
                reset: will wipe all calendar data and quit the program; THERE IS NO WAY TO RECOVER LOST DATA; USAGE: reset\n
                sum: will print a summary of the specified period; You can use a month name, 'month' to use the current month,
                     year to summarize current whole year, or enter the 4 digit year to summarize a previous year; USAGE: sum period\n
                score: allows you to perform various functions related to the scoring of habits;
                       USAGE: 'score habit points' to edit the score with a given habit OR 'score view' to print all habits and associated scores.""")
                
    #takes an arguement and logs it on specific day
    def log_habit(args, months):
        try:
            if args[1].lower().strip() != "today":
                months[args[1].upper()][(int(args[2]) - 1)].append(args[0].upper())
            else:
                time = datetime.datetime.now()
                day = int(time.strftime("%d"))
                month = time.strftime("%b").upper()
                months[month][(day-1)].append(args[0].upper())
        except (ValueError, KeyError):
            print("invalid input, use format <log habit month day>")
        except IndexError:
            print("Specifications not found, use format <log habit month day>")

    def sum_habits_year(counts, months, score_data):
                period_score = 0
                for month, days in months.items():
                    for day in days:
                        if not day:
                            continue
                        else:
                            for habit in day:
                                try:
                                    period_score += int(score_data[habit])
                                except KeyError:
                                    pass
                                if habit not in counts.keys():
                                    counts[habit] = 1
                                else:
                                    counts[habit] += 1 
                return counts, period_score

        
    #prints the month specified in terminal, or searches for one

    def print_month(args, months):
        if not args or args[0].upper() not in months: 
            print("specification invalid, please use format: view month or use command \"help\" for more guidance")
            return
        else:
            user_month = args[0].upper()
        for i, day in enumerate(months[user_month], start=1):
            if len(day)==0:
                print(f"[{i}]", end="")
            else:
                print("[" + "/".join(day) + "]", end="")
            if i % 7 == 0:
                print()
            if (i) == len(months[user_month]):
                print()
            
    def sum_habits(args, months, score_data):
        try:
            counts = {}
            sum_period = args[0].lower().strip()
            if  sum_period == "year":
                counts, score = sum_habits_year(counts, months, score_data)
                print_summary(counts, score)
            elif Path.exists(data_path/ f"habitData-{sum_period}.json"): 
                with open(data_path / f"habitData-{sum_period}.json", "r") as f:
                    non_year_months = json.load(f)
                sum_habits_year(counts, non_year_months)
                print_summary(counts)
            else:
                period_score = 0                
                if sum_period == "month":
                    current_time = datetime.datetime.now()
                    user_month = current_time.strftime("%b").upper()
                else:
                    user_month = args[0].upper()
                for day in months[user_month]:
                    if not day:
                        continue
                    else:
                        for habit in day:
                            try:
                                period_score+=int(score_data[habit])
                            except KeyError:
                                pass
                            if habit not in counts.keys():
                                counts[habit] = 1
                            else:
                                counts[habit] += 1   
                print_summary(counts, period_score)

        except KeyError:
            print("Specifications not found, please use format >sum month/year; use command help for more info")

        
    # removes a habit from the given date arguments

    def remove_habit(args, months):
        try:
            if args[1].lower().strip() != "today":
                user_month = args[1].upper()
                day = (int(args[2]) - 1)
                habit = args[0].upper()
                months[user_month][day].remove(habit)
            else:
                time = datetime.datetime.now()
                day = int(time.strftime("%d"))
                month = time.strftime("%b").upper()
                habit = args[0].upper()
                months[month][(day-1)].remove(habit)                
        except ValueError:
            print("Habit not found")
        except (IndexError, KeyError):
            print("Specifications not found, use format <remove habit month day>")

    def full_reset():
        failsafe=input('Are you sure? proceeding will wipe all habit related data and give you a blank calendar. type "RESET" to proceed\n')
        if failsafe.strip() =="RESET":
            months_main = gen_empty_data("months")
            save_data(months_main)
            score_data=gen_empty_data("score")
            save_data("score")
    
    def modify_score_data(args: list, score_data: dict) -> None:
        try:
            if args[0].lower() == "view":
                for habit, assigned_score in score_data.items():
                    print(f"Habit: {habit}, Score: {assigned_score}")
                return
            if args[0].lower() == "remove":
                habit_entry: str = args[1].upper()
                del score_data[habit_entry]
                return
            else:
                habit: str = args[0].upper()
                new_score: int = int(args[1])
                score_data[habit] = new_score
                return
        except IndexError:
            print("specifications not found, use format '>score habit points'")
        except ValueError:
            print("please enter a number for the new score value, use format '>score habit points")

    while True:
        user_input = input(">").lower().split()
        if not user_input:
            continue

        command= user_input[0]
        user_args = user_input[1:]
        match command:
            case "view":
                print_month(user_args, months_main)
            case "log":
                log_habit(user_args, months_main)
            case "sum":
                sum_habits(user_args, months_main, score_data)
            case "remove":
                remove_habit(user_args, months_main)
            case "reset":
                full_reset()
            case "help":
                print_help()
            case "score":
                modify_score_data(user_args, score_data)
            case "save":
                save_data(months_main, "months")
                save_data(score_data, "score")
            case _:
                print("unrecognized command, use help for guidance")
                continue

except KeyboardInterrupt:
    subprocess.run("clear")
    save_data(months_main, "months")
    save_data(score_data, "score")
    print("program exited successfully")