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
    def convert_datestring_dateobject(date_item: list or str, data_type_entered: str) -> str or list:
        if data_type_entered == "date_string":
            date_item = date_item.split("-") # [mm, dd, yyyy]
            for index, item in enumerate(date_item):
                if not date_item[index].isdigit():
                    print("when entering a date please use format mm-dd-yyyy, the only non-number characters should be the dashes")
                    return "non_digit_error"
                date_item[index] = int(item)
            if date_item[0] > 12 or date_item[1] > 31 or date_item[0] == 2 and date_item[1] > 28 or date_item[2] < 1000:
                print("Please enter a valid date, using format mm-dd-yyyy")
                return "non_date_error"
            new_dateobject = datetime.date(date_item[2], date_item[0], date_item[1])
            return new_dateobject

        if data_type_entered == "date_object":
            new_datestring = date_item.strftime("%m-%d-%Y")
            return new_datestring

    def print_strikethrough(message: str) -> None:
        print(f"\033[9m{message}\033[0m")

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
            print("returning new month data")
            return months_main
        if data_type == "score":
            score_data = {

            }
            
            return score_data
        if data_type == "to_do_daily":
            to_do_daily_main = ["", []]
            print("returning new to-do")
            return to_do_daily_main
        
        if data_type == "to_do_schedule":
            to_do_schedule_main = {}
            print("returning new schedule data")
            return to_do_schedule_main

    def save_data(data: dict, data_type: str) -> None: 
        if data_type == "months":
            with open(habit_data_path, "w") as f:
                json.dump(data, f, indent=4)
            print("saving month data")
        
        if data_type == "score":
            with open(score_data_path, "w") as f:
                json.dump(data, f, indent=4)
            print("saving Score data")
        
        if data_type == "to_do_daily":
            with open(to_do_daily_data_path, "w") as f:
                json.dump(data, f, indent=4)
            print("saving to do daily data")
       
        if data_type == "to_do_schedule":
            with open(to_do_schedule_data_path, "w") as f:
                json.dump(data, f, indent=4)
            print("saving to-do schedule info")

    habit_data_file_name=f"habitData-{current_year}.json"
    score_data_file_name="scoreData.json"
    to_do_daily_data_file_name = "to_do_daily.json"
    to_do_schedule_data_file_name = "to_do_schedule.json"
     #checks if there is a currently existing file, if not, creates data and saves it, else opens file
    
    if not data_path.exists():
        Path.mkdir(data_path)
        print("""
new user detected, use the help menu or revisit the GitHub page if you get lost https://github.com/k01ph1sh/HabitTracker!
if you discover any bugs please let me know!\n""")

    habit_data_path = Path(data_path / habit_data_file_name)
    score_data_path = Path(data_path / score_data_file_name)
    to_do_daily_data_path = Path(data_path / to_do_daily_data_file_name)
    to_do_schedule_data_path = Path(data_path / to_do_schedule_data_file_name)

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

    if not to_do_daily_data_path.exists():
        to_do_daily_main = gen_empty_data("to_do_daily")
        save_data(to_do_daily_main, "to_do_daily")
    else:
        with open(to_do_daily_data_path, "r") as f:
            to_do_daily_main = json.load(f)
        
                
    if not to_do_schedule_data_path.exists():
        to_do_schedule_main = gen_empty_data("to_do_schedule")
        save_data(to_do_schedule_main, "to_do_schedule")
    else:
        with open(to_do_schedule_data_path, "r") as f:
            to_do_schedule_main = json.load(f)
        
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
                FOR MONTHS, USE ONLY FIRST THREE (3) LETTERS, AND FOR DAYS USE ONLY NUMBERS, A VALUE SURROUNDED BY <> MEANS IT IS USER INPUT!\n
                EXIT THE PROGRAM USING CTR+C, DO NOT CLOSE TERMINAL WINDOW BEFORE THAT IT WILL NOT SAVE YOUR CHANGES\n
                Possible month values: jan, feb, mar, apr, may, jun, jul, aug, sep, oct, nov, dec.\n
                COMMANDS:\n
                view: used to print a specific month; USAGE: view <month>\n
                log: used to log a habit on a specific day; USAGE: log <habit> <month> <day>; can substitue <month> <day> with "today"\n
                remove: used to remove a habit from a specific day; USAGE: remove <habit> <month> <day>; can substitute <month> <day> with "today" to use the current date\n
                reset: will wipe all calendar data and quit the program; THERE IS NO WAY TO RECOVER LOST DATA; USAGE: reset\n
                save: saves all user data mid-program instead of before exiting, periodic use recommended\n
                sum: will print a summary of the specified period; You can use a month name, 'month' to use the current month,
                     year to summarize current whole year, or enter the 4 digit year to summarize a previous year; USAGE: sum <period>\n
                score: allows you to perform various functions related to the scoring of habits;
                       USAGE: 'score <habit> <points>' to edit the score with a given habit OR 'score view' to print all habits and associated scores.\n
                to-do: allows you to perform various functions related to the to-do part of this app
                    to-do add/remove <habit>: adds or removes specified habit to today's to-do list
                    to-do schedule <habit>: allows you to schedule a habit in advance
                    to-do complete/uncomplete <habit>: used to change the status of different to-do items
                    to-do view: view today's to-do items
                    to-do view schedule: to view all future scheduled items""")
                
    #takes an arguement and logs it on specific day
    def log_habit(args, months):
        try:
            if args[-1].lower().strip() != "today":
                user_month = args[-2].upper()
                user_day = (int(args[-1])-1)
                habit = " ".join(args[0:-2]).upper()
                months[user_month][user_day].append(habit)
            else:
                time = datetime.datetime.now()
                day = (int(time.strftime("%d")) -1 )
                month = time.strftime("%b").upper()
                habit = " ".join(args[0:-1]).upper()
                months[month][(day)].append(habit)
        except (ValueError, KeyError):
            print("specifications not found, use format log <habit> <month> <day>")
        except IndexError:
            print("Specifications not found, use format log <habit> <month> <day>")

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
            if args[-1].lower().strip() != "today":
                user_month = args[-2].upper()
                day = (int(args[-1]) - 1)
                habit = " ".join(args[0:-2]).upper()
                months[user_month][day].remove(habit)
            else:
                time = datetime.datetime.now()
                day = int(time.strftime("%d"))
                month = time.strftime("%b").upper()
                habit = " ".join(args[0:-1]).upper()
                months[month][(day-1)].remove(habit)                
        except ValueError:
            print("Habit not found")
        except (IndexError, KeyError):
            print("Specifications not found, use format <remove habit month day>")

    def full_reset():
        failsafe=input('Are you sure? proceeding will wipe all habit related data and give you a blank calendar. type "RESET" to proceed\n')
        if failsafe.strip() =="RESET":
            months_main = gen_empty_data("months")
            save_data(months_main, "months")

            score_data=gen_empty_data("score")
            save_data(score_data, "score")

            to_do_daily = gen_empty_data("to_do_daily")
            save_data(to_do_daily, "to_do_daily")

            to_do_schedule = gen_empty_data("to_do_schedule")
            save_data(to_do_schedule, "to_do_schedule")
    
    def modify_score_data(args: list, score_data: dict) -> None:
        try:
            if args[0].lower() == "view":
                for habit, assigned_score in score_data.items():
                    print(f"Habit: {habit}, Score: {assigned_score}")
                return
            if args[0].lower() == "remove":
                habit_entry: str = " ".join(args[1:]).upper()
                del score_data[habit_entry]
                return
            else:
                habit: str = " ".join(args[0:-1]).upper()
                new_score: int = int(args[-1])
                score_data[habit] = new_score
                return
        except IndexError:
            print("specifications not found, use format 'score <habit> <points>'")
        except ValueError:
            print("please enter a number for the new score value, use format 'score <habit> <points>")

    def modify_to_do(args: list, to_do_daily: list, to_do_schedule: dict = None) -> None:
        current_date = datetime.datetime.now()
        current_date_string = current_date.strftime("%m-%d-%Y")
        command = args[0]
        if len(args)>1:
            to_do_item = " ".join(args[1:]).strip()
        else:
            to_do_item = ""

        if to_do_daily[0] != current_date_string:
            sticky_to_do_items = []
            for item in to_do_daily[1]:
                if not item.endswith("-completed") and item not in to_do_schedule.keys():
                    sticky_to_do_items.append(item)

            to_do_daily[1] = sticky_to_do_items
            to_do_daily[0] = current_date_string
            print("updating daily")
            for scheduled_item, dates_list in to_do_schedule.items():
                if current_date_string in dates_list:
                    modify_to_do(["add", scheduled_item], to_do_daily, scheduled_item)
                    del dates_list[:(dates_list.index(current_date_string)+1)]


        match command:
            case "add":
                to_do_daily[1].append(to_do_item)

            case"remove":
                if to_do_item not in to_do_daily[1]:
                    print("to-do not found, use format 'to-do remove item' or 'to-do view' to see what is acutally logged")
                    return
                to_do_daily[1].remove(to_do_item)

            case "complete":
                if to_do_item not in to_do_daily[1]:
                    print("to-do not found, use format 'to-do complete item' or 'to-do view' to see what is acutally logged")
                    return                
                to_do_daily[1][to_do_daily[1].index(to_do_item)] = f"{to_do_item}-completed"

            case "uncomplete":
                if f"{to_do_item}-completed" not in to_do_daily[1]:
                    print("to-do not found, use format 'to-do uncomplete item' or 'to-do view' to see what is acutally logged")
                    return
                to_do_daily[1][to_do_daily[1].index(f"{to_do_item}-completed")] = f"{to_do_item}".removesuffix("-completed")
            case "view":
                if not to_do_item or to_do_item != "schedule":   
                    print("TO-DO:")
                    for item in to_do_daily[1]:
                        if not item.endswith("-completed"):
                            print(f"[ ] - {item}")
                        else:
                            print("[x] - ", end="")
                            print_strikethrough(item.removesuffix("-completed"))
                    return

                else: 
                    print("SCHEDULED ITEMS:")
                    
                    for  item, date_list in to_do_schedule.items():
                        if len(date_list) == 1:
                            print(f"{item}: scheduled on {date_list[0]}")
                            continue
                        first_occurence = convert_datestring_dateobject(date_list[0], "date_string")
                        second_occurence = convert_datestring_dateobject(date_list[1], "date_string")
                        difference_days = (second_occurence - first_occurence).days
                        print(f"{item}: scheduled from {date_list[0]} to {date_list[-1]}; repeates every {difference_days} day(s)")
                    return

            
            case "schedule":
                if not to_do_item:
                    print("no scheduleable item found, please use format: 'to-do schedule task' or use command 'help' for more options")
                    return
                repeat = input("should it repeat? (Y/N): ").upper().strip()
                if repeat == "Y":
                    repeat_frequency_days = int(input("how often should it repeat (in days): "))
                    start_date = input("when should it start?, use format mm-dd-yyyy or today for the current date: ").lower().strip()
                    if start_date == "today" or start_date == current_date_string:
                        start_date = current_date_string
                        modify_to_do(["add", to_do_item], to_do_daily, to_do_schedule)

                    end_date = input("when should it end?, use format mm-dd-yyyy: ").lower().strip()

                    start_date_list = (start_date.split("-")) #[mm, dd, yyyy]
                    for index, item in enumerate(start_date_list):
                        start_date_list[index]=int(item)

                    end_date_list = (end_date.split("-"))
                    for index, item in enumerate(end_date_list):
                        end_date_list[index] = int(item)

                    end_date_datetimeobj = datetime.date(end_date_list[2], end_date_list[0], end_date_list[1])
                    last_date_appended = datetime.date(start_date_list[2], start_date_list[0], start_date_list[1])

                    time_interval = datetime.timedelta(days=repeat_frequency_days) 
                    dates_scheduled = [convert_datestring_dateobject(last_date_appended, "date_object")] 

                    while last_date_appended <= end_date_datetimeobj and last_date_appended + time_interval <= end_date_datetimeobj:
                        new_date = last_date_appended + time_interval
                        dates_scheduled.append(convert_datestring_dateobject(new_date, "date_object"))
                        last_date_appended=new_date

                    to_do_schedule[to_do_item] = dates_scheduled
                if repeat == "N":
                    date = input("please select a day, use format mm-dd-yyyy: ")

                    #print(convert_datestring_dateobject(date, "date_string"))
                    #print(type(convert_datestring_dateobject(date, "date_string")) ==  str)
                    
                    if type(convert_datestring_dateobject(date, "date_string")) !=  str:
                        to_do_schedule[to_do_item] = [date]
                        return
                    else:
                        print("error encountered, not running")
                    return
                if repeat != "N" and repeat!= "Y":
                    print("please enter a valid response (Y/N)")


            case "unschedule":
                if to_do_item in to_do_schedule:
                    del to_do_schedule[to_do_item]

            case _ :
                print(command)
                print("specification not found, use command 'help' for a list of valid commands")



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
                save_data(to_do_daily_main, "to_do_daily")
                save_data(to_do_schedule_main, "to_do_schedule")
            case "to-do":
                modify_to_do(user_args, to_do_daily_main, to_do_schedule_main)
            case _:
                print("unrecognized command, use help for guidance")
                continue

except KeyboardInterrupt:
    subprocess.run("clear")
    save_data(months_main, "months")
    save_data(score_data, "score")
    save_data(to_do_daily_main, "to_do_daily")
    save_data(to_do_schedule_main, "to_do_schedule")
    print("program exited successfully")