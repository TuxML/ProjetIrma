#!/usr/bin/python3

## @file tuxml_depLog.py
#  @author LE FLEM Erwan
#  @author MERZOUK Fahim
#  @copyright Apache License 2.0
#  @brief TODO
#  @details Log util intented to log the resolving of missing dependencies.
#  For each missing file durring the compilation, we want to log  which packages
#  we downloaded to obtains this file.
#  This util is only intended to log the installation of missing packages failing
#  the compilation, not to log the preinstalled package.


import csv
import os
import tuxml_settings as tset


log = dict()
status = dict()
candidates = dict()


## @author  LE FLEM Erwan
#  @author  MERZOUK Fahim
#
#  @brief   TODO
#  @details TODO
#
#  @param   missing_file TODO
#  @param   missing_packages TODO
def log_candidates_packages(missing_file, missing_packages):
    candidates[missing_file] = missing_packages


## @author  LE FLEM Erwan
#  @author  MERZOUK Fahim
#
#  @brief   Log the installation of the given missing package to solve the dependencie
#  to the given missing file.
#  @details TODO
#
#  @param   missing_file TODO
#  @param   missing_package TODO
#
#  @warning You should really call this method in the same order you download the
#  given missing package as the order is relevent.
def log_install(missing_file, missing_package):
        mapping = log.get(missing_file)
        if (mapping is None):
            mapping = list()
            mapping.append(missing_package)

        else:
            mapping.append(missing_package)

        log[missing_file] = mapping


## @author  LE FLEM Erwan
#  @author  MERZOUK Fahim
#
#  @brief   Log the success or the faillure for resolving the given missing file
#  @details TODO
#
#  @param   missing_file TODO
#  @param   isSuccess TODO
def log_status(missing_file, isSuccess):
    status[missing_file] = isSuccess


## @author  LE FLEM Erwan
#
#  @brief   Export the resolved missing dependancies as a CSV file
#  @details The export file is tuxml_depLog.csv and is stored in the in the log directory
#  (i.e tset.LOG_DIR)
def export_as_csv():

    if not os.path.exists(tset.PATH + tset.LOG_DIR):
        os.makedirs(tset.PATH + tset.LOG_DIR)

    with open(tset.PATH + tset.LOG_DIR + '/tuxml_depLog.csv', 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, ("Missing files encountered", "Missing packages installed","Resolution successfull"))
        writer.writeheader()
        for k in log.keys():
            if status.get(k) is None:
                status[k] = True
            writer.writerow({"Missing files encountered" : k, "Missing packages installed" : log[k], "Resolution successfull":status[k]})


## @author  LE FLEM Erwan
#  @author  MERZOUK Fahim
#
#  @brief   TODO
#  @details TODO
def main():
    # While testing, we export the file in core directory.
    tset.PATH = os.path.dirname(os.path.abspath( __file__ ))
    log_install("FIle1", "missing_package1")
    log_install("FIle1", "missing_package11")
    log_status("FIle1", False)
    log_install("FIle2", "missing_package2")
    log_status("FIle2", True)
    log_install("FIle3", "missing_package3")
    log_install("FIle3", "missing_package4")
    log_install("FIle3", "missing_package5")
    log_status("FIle3", True)
    log_install("FIle6", "missing_package6")
    log_status("FIle6", False)
    log_install("FIle1000", "missing_package1000_1")
    log_install("FIle1000", "missing_package1000_1")
    log_status("FIle1000", True)
    export_as_csv()


if __name__ == '__main__':
    main()
