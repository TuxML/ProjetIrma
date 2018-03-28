## @file tuxml_common.py
#  @author LE FLEM Erwan, LEBRETON Mickaël, MERZOUK Fahim
#  @copyright Apache License 2.0
#  @brief blabla
#  @details bloblo


import subprocess
import shutil
import time
import sys
import tuxml_settings as tset


## @author  LEBRETON Mickaël
#
#  @brief   Pretty Printer which allow us to print the date in VERBOSE mod
#  @details TODO
def pprint(s, message):
    code = [
        tset.LIGHT_GREEN,     # success
        tset.LIGHT_RED,       # error
        tset.WHITE,           # default
        tset.GRAY,            # debug
        tset.LIGHT_ORANGE     # warning
    ]

    NC = tset.WHITE

    date    = tset.LIGHT_BLUE_1 + time.strftime("[%Y-%m-%d %H:%M:%S GMT] ", time.localtime(time.time()))
    func    = tset.GRAY + "[" + sys._getframe(1).f_code.co_name + "] "
    msg     = code[s] + message + NC

    if tset.VERBOSE == 1:
        print(msg)
    elif tset.VERBOSE == 2:
        print(date + msg)
    else:
        print(date + func + msg)


## @author  LE FLEM Erwan, MERZOUK Fahim
#
#  @brief   Get the package manager presents on the system
#  @details TODO
#
#  @returns String The name of the first supported package manager
#  @returns None   If no supported packages manager has been found
def get_package_manager():
    pprint(2, "Finding package manager")

    pkg_managers = ["apt-get", "pacman", "dnf", "yum", "emerge", "zypper"]
    for manager in pkg_managers:
        if shutil.which(manager): # remplacer par shutil.which(manager) ???
            pprint(0, "Package manager is " + manager)
            return manager

    pprint(1, "Unsupported package manager")
    return None


## @author  LE FLEM Erwan, MERZOUK Fahim, LEBRETON Mickaël
#
#  @brief   Install the list of given packages
#  @details TODO
#
#  @returns -2 Package manager not supported
#  @returns -1 Unable to install the packages
#  @returns  0 Successfull install
def install_packages(missing_packages):
    pprint(2, "Installing packages : " + " ".join(missing_packages))

    manager_to_cmd = {
        "apt-get": " -y install ",
        "pacman": " -S --noconfirm ",
        "dnf": " -q install ",
        "yum": " -y install ",
        "emerge" : " --quiet-build=y -a ",
        "zypper": " --non-interactive install "
    }

    status = subprocess.call([tset.PKG_MANAGER + manager_to_cmd[tset.PKG_MANAGER] + " ".join(missing_packages)], stdout=tset.OUTPUT, stderr=tset.OUTPUT, shell=True)

    if status != 0:
        pprint(1, "Some packages were not found, installation stoped")
        return -1
    else:
        pprint(0, "All the packages were found and installed")
        return 0


## @author  LE FLEM Erwan, MERZOUK Fahim, LEBRETON Mickaël
#
#  @brief   Update the package database
#  @details TODO
#
#  @returns -1 Unable to update the package databate
#  @returns  0 Successfull update
#
#  @todo check on https://wiki.archlinux.org/index.php/System_maintenance#Partial_upgrades_are_unsupported
#  about potential issues using -Sy instead of -Syu before installing pkgs.
def update_system():
    pprint(2, "Updating packages repositories")

    manager_to_cmd = {
        "apt-get": " update && apt-file update",
        "pacman": " -Sy",
        "dnf": " -y update",
        "yum": " -y update",
        "emerge" : " --sync",
        "zypper": " refresh"
    }

    print(tset.GRAY, end='')
    status = subprocess.call([tset.PKG_MANAGER + manager_to_cmd[tset.PKG_MANAGER]], stdout=tset.OUTPUT, stderr=tset.OUTPUT, shell=True)

    if status != 0:
        pprint(1, "Error while updating packages repositories")
        return -1
    else:
        pprint(0, "Packages repositories updated")
        return 0
