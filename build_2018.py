import ROOT
from ROOT import *
import os
from array import array
import math
from math import *
import sys
import glob
import csv
import ctypes
from ctypes import *
import XRootD
from pyxrootd import client
import numpy as np

from buildfile_2018 import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/TTBar_UL_nano_10_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/TTBar_UL_Truth_nano_10_merged.root"
	
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/ZJet_UL_10.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/ZJet_UL_Truth_10.root"
	
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/WJet_UL_10.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/WJet_UL_Truth_10.root"
	
	
	# Temporarily use 2018 QCD
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/QCD_UL_10.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/QCD_UL_Truth_10.root"
	
	dfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak/Data_UL_10.root"
	
	
	name = "WpeakTemplates_2018"
	RData = Build(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, dfile1)
	print("WPeak Template Plots Finished")
