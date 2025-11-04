# -*- coding: utf-8 -*-
"""
Proyecto: Calendario de consola
Autor: Brahian Mejía
Descripción:
  Este programa permite al usuario agregar, ver, actualizar y eliminar eventos
  en un calendario. Los eventos se guardan en un archivo de texto para mantenerlos
  disponibles entre ejecuciones.
"""

from time import sleep, strftime
from datetime import datetime
import os

USER_FIRST_NAME = "Brahian"
FILE_NAME = "events.txt"
calendar = {}


# ===============================
# FUNCIONES AUXILIARES
# ===============================

def load_events():
    """Carga los eventos guardados desde el archivo."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                date, event = line.strip().split(" | ")
                calendar[date] = event


def save_events():
    """Guarda los eventos actuales en el archivo."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for date, event in calendar.items():
            f.write(f"{date} | {event}\n")


def is_valid_date(date_str):
    """Valida el formato MM/DD/YYYY."""
    try:
        datetime.strptime(date_str, "%m/%d/%Y")
        return True
    except ValueError:
        return False


# ===============================
# FUNCIONES PRINCIPALES
# ===============================

def welcome():
    print(f"Welcome, {USER_FIRST_NAME}.")
    print("Calendar starting...")
    sleep(1)
    print("Today is: " + strftime("%A %B %d, %Y"))
    print(strftime("%H:%M:%S"))
    sleep(1)
    print("What would you like to do?")


def start_calendar():
    """Bucle principal del calendario."""
    load_events()
    welcome()

    start = True
    while start:
        user_choice = input("\nA to Add, U to Update, V to View, D to Delete, X to Exit: ").upper()

        if user_choice == 'V':
            if len(calendar.keys()) < 1:
                print("Calendar empty.")
            else:
                print("\nYour events:")
                for date, event in calendar.items():
                    print(f"{date} : {event}")

        elif user_choice == 'A':
            event = input("Enter event: ")
            date = input("Enter date (MM/DD/YYYY): ")

            if not is_valid_date(date):
                print("Invalid date format! Please use MM/DD/YYYY.")
            else:
                calendar[date] = event
                save_events()
                print("Event added successfully.")

        elif user_choice == 'U':
            date = input("Enter date to update (MM/DD/YYYY): ")
            if date in calendar:
                new_event = input("Enter new event: ")
                calendar[date] = new_event
                save_events()
                print("Event updated successfully.")
            else:
                print("No event found for that date.")

        elif user_choice == 'D':
            date = input("Enter date to delete (MM/DD/YYYY): ")
            if date in calendar:
                del calendar[date]
                save_events()
                print("Event deleted successfully.")
            else:
                print("No event found for that date.")

        elif user_choice == 'X':
            print("Exiting calendar...")
            start = False
        else:
            print("Invalid command entered.")

start_calendar()
