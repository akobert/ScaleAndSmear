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

from buildfile import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/TTBar_UL_nano_10_2017_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/TTBar_UL_Truth_nano_10_2017_merged.root"
	
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/ZJet_UL_10_2017.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/ZJet_UL_Truth_10_2017.root"
	
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/WJet_UL_10_2017.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/WJet_UL_Truth_10_2017.root"
	
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/QCD_UL_10_2017.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/QCD_UL_Truth_10_2017.root"
	
	dfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak/Data_UL_10_2017.root"
	
	
	name = "WpeakTemplates_2017"
	RData = Build(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, dfile1)
	print("WPeak Template Plots Finished")
