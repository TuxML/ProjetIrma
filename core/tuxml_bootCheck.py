#!/usr/bin/python3
# -*- coding: utf-8 -*-

## @file tuxml_bootCheck.py
#  @author CHEDOTAL Corentin
#  @copyright Apache License 2.0
#  @brief blabla
#  @details bloblo


import subprocess
import time
import re
import tuxml_common as tcom
import tuxml_settings as tset


## @author  CHEDOTAL Corentin
#
#  @brief   Function used to boot up a given kernel
#  @details TODO
#
#  @returns -3 the subprocess call failed for whatever reason
#  @returns -2 the check timed out
#  @returns -1 the kernel did not boot
#  @returns  0 successfull boot
#
#  @warning USES qemu-system-x86_64 !
def boot_try():
	tcom.pprint(2, "Launching boot test on kernel")

	cmd = "qemu-system-x86_64"
	sbStatus = subprocess.call(["mkinitramfs","-o", tset.PATH + "/arch/x86_64/boot/initrd.img-4.13.3"], stdout=tset.OUTPUT, stderr=tset.OUTPUT)

	if sbStatus == 0:
		procId = subprocess.Popen([cmd, "-kernel", tset.PATH + "/arch/x86_64/boot/bzImage", "-initrd", tset.PATH + "/arch/x86_64/boot/initrd.img-4.13.3", "-m", "1G", "-append", "console=ttyS0,38400", "-serial", "file:serial.out"], stdout=tset.OUTPUT, stderr=tset.OUTPUT)

		rndCounter = 1
		status = 1

		time.sleep(5)
		outFile = open("serial.out",mode='r')

		while status == 1:
			time.sleep(10)
			# tcom.pprint(3, "Reading output file for boot end, attempt".format(rndCounter))
			fileData = outFile.read()

			if re.search("(initramfs)", fileData):
				tcom.pprint(0, "Shell detected, kernel successfully booted")
				status = 0

			if re.search("end Kernel panic", fileData):
				tcom.pprint(1, "Kernel panic detected, kernel probably failed to boot")
				status = -1

			if rndCounter == 11: # default 51
				tcom.pprint(1, "More than 60 attempts at reading, possible infinite loop in boot process, interrupting")
				status = -2

			rndCounter = rndCounter + 1

		procId.terminate() # <-- terminate the process
		outFile.close()
		return status
	else:
		return -3
