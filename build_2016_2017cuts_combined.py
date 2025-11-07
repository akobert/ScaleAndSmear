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

from buildfile_2016_combined import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/TTBar_UL_nano_10_2016_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/TTBar_UL_Truth_nano_10_2016_merged.root"
	
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/ZJet_UL_10_2016.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/ZJet_UL_Truth_10_2016.root"
	
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/WJet_UL_10_2016.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/WJet_UL_Truth_10_2016.root"
	
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/QCD_UL_10_2016.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/QCD_UL_Truth_10_2016.root"

	ifile9 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/TTBar_UL_nano_10_2016APV_merged.root"
	ifile10 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/TTBar_UL_Truth_nano_10_2016APV_merged.root"
	
	ifile11 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/ZJet_UL_10_2016APV.root"
	ifile12 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/ZJet_UL_Truth_10_2016APV.root"
	
	ifile13 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/WJet_UL_10_2016APV.root"
	ifile14 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/WJet_UL_Truth_10_2016APV.root"
	
	ifile15 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/QCD_UL_10_2016APV.root"
	ifile16 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/QCD_UL_Truth_10_2016APV.root"
			
	dfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_2017cuts/Data_UL_10_2016.root"
	dfile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_2017cuts/Data_UL_10_2016APV.root"

	
	
	name = "WpeakTemplates_2016_2017cuts_combined"
	RData = Build(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, ifile9, ifile10, ifile11, ifile12, ifile13, ifile14, ifile15, ifile16, dfile1, dfile2)
	print("WPeak Template Plots Finished")
