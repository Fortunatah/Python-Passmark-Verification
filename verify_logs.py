##This python script will serve as a script
## to verify log file exists on network drive

########################
#       Rev 1.0        #
#  Hayden J Fortunata  #
########################


##      IMPORTS     ##

import os
import subprocess
import sys


##      VARIABLES     ##

current_file = os.path.abspath(__file__)

##      FUNCTIONS     ##

    ## use match to find the ip address
def verify_ip_adress( line ):
    ## Ip address can be changed
    ipAdress = "xxx.xxx.xxx.xxx" ## did not want to show real IP adress
    ## check it is in there
    if ipAdress in line:
        print("Machine is network drive and ready to go!")
    else:
        sys.exit("Machine is not on network drive\n" \
                "Please talk to IT or Production Engineers")


    ## find the ip address
def get_unc_path(drive_letter):
    ## this will show us the network configuration
    ## try it first
    try:
        result = subprocess.run(
            ["net", "use", drive_letter],
            capture_output=True, 
            text=True,
            check = True ## raises calledprocessorerror
        ).stdout
    except subprocess.CalledProcessError as e:
        print("Error running 'net use':", e)
        print("Output:", e.stdout)
        print("Error Output:", e.stderr)
    except Exception as e:
        print("Unexpected error:", e)

    ## split the results into an array if try worked
    if result:
        resultArray = result.splitlines()
        for line in resultArray:
            ## if remote name is in the line send it to be 
            ## verified
            if "Remote name" in line:
                verify_ip_adress(line)
    else:
        ## if it did not work, exit
        sys.exit("Not on Network drive")

    ## get the drive letter
def get_drive_letter( path ):
    drive = os.path.splitdrive(os.path.abspath(path))[0]
    ## send it to grab the IP address
    get_unc_path(drive)
    ## if everything is good return the drive
    return drive

    ## general use function
def verify_os_path( path ):
    if os.path.exists( path ):
        return True
    
    ## verify the serial numbers exist
def verify_serial_numbers(customerPath):
    ## grab the serial number from user
    while True:
        ## scan the serial number and verify it's true
        serialNum = input("Enter/Scan the serial number in: ")
        serialNum_path = f"{customerPath}\\{serialNum}.txt"
        if verify_os_path(serialNum_path):
            print(f"{serialNum} passed Passmark\n")
        else:
            print(f"{serialNum} not found in Passmark folder\n")
    
##      MAIN        ##

def main():
    ## start with a clean screen
    os.system("cls")
    ## let us verify we are on the network
    ## send the path    
    drive = get_drive_letter( current_file )
    ## grab the customer needed
    customer = input("Enter the name of the customer: ")
    ## see if customer exists
    ## if not exit with failure code
    customerPath = f"{drive}\\{customer}"
    customerExists = verify_os_path(customerPath)
    if customerExists != True:
        sys.exit(f"{customer}folder does not exists")
    ## if everything passed lets start verifying some
    ## serial numbers!!
    verify_serial_numbers(customerPath)


if __name__ == "__main__":
    main()

