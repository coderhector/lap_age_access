# __project__: "lap age access"
# __description__: ""
# __author__: "Héctor Rodríguez"
# __email__: "coderhector@gmail.com"
# __version__: "0.0.1"
# __date__: ""
# __software__: "Python"
# __site__: "Hecho en México"

import sys, subprocess

# flag:
option = ""
# main list:
records = []

while option != "0":

    # main function:
    def get_age():

        # limpia la terminal:
        subprocess.call(["cmd.exe","/C","cls"])
        print("type '0' to go out!\n")

        # print pretty:
        def getting_out():

            print("-"*40,"\n  LAP     AGE       ACCESS\n","-"*40)
            n = 1
            for j in records:
                print("{0: ^8}{1: ^9}{2: ^16}".format( n, j[0], j[1] ))
                n += 1
            print("."*40)
            sys.exit()

        # get data:
        age = input("Get age : ")
        if age == "0": getting_out()

        while age.isdigit() == False:
            print("Get a numeric value, please!\n")
            age = input("Get age : ")
            if age == "0": getting_out()

        evaluate_access = ( "Not pass" if int(age) < 18 else "Pass" )


        data = (age, evaluate_access)
        records.append(data)

        # recursive operation:
        get_age()

    # call main function:
    get_age()