__project__: "get age"
__description__: ""
__author__: "Héctor Rodríguez (coderhector@gmail.com)"
__version__: "0.0.1"
__date__: ""
__software__: "Python"
__license__: ""
__site__: "Frontera Coahuila, México"

import sys, subprocess, time

# flag:
option = "1"
# main list:
lst = []

while option != "0":

    # V A L I D A T I O N :
    # main function:
    def get_age():

        subprocess.call(["cmd.exe","/C","cls"])
        print("GETTING AGE...")
        print("type '0' to go out!\n")

        # print pretty:
        def getting_out():
            print("\n\nStored age :")
            print("-"*40,"\n")

            print("TRYING     AGE       ACCESS")
            n = 1
            for j in lst:
                print("{0: ^8}{1: ^9}{2: ^15}".format( n, j[0], j[1] ))
                n += 1
            print("."*30,"Finish action!")
            sys.exit()

        # get data:
        age = input("Get age : ")
        if age == "0": getting_out()

        while age.isdigit() == False:
            print("Get a numeric value, please!\n")
            age = input("Get age : ")
            if age == "0": getting_out()

        res = ( "Not pass" if int(age) < 18 else "Pass" )
        # print(res)
        out = (age,res)
        lst.append(out)
        [print(*i) for i in lst]
        time.sleep(2.0)

        # recursive operation:
        get_age()

    # call main function:
    get_age()

# GETTING AGE...
# type '0' to go out!
#
# Get age : 0
#
#
# Stored age :
# ----------------------------------------
#
# TRYING     AGE       ACCESS
#    1       18         Pass
#    2       16       Not pass
#    3       45         Pass
#    4       32         Pass
#    5       90         Pass
#    6        4       Not pass
#    7       11       Not pass
# .............................. Finish action!
