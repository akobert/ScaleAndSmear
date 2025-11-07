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

from buildfile_2016_combined_NEW import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/TTBar_UL_nano_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/TTBar_UL_Truth_nano_merged.root"
	
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/ZJet_UL.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/ZJet_UL_Truth.root"
	
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/WJet_UL.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/WJet_UL_Truth.root"
	
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/QCD_UL.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/QCD_UL_Truth.root"

	ifile9 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/TTBar_UL_nano_2016APV_merged.root"
	ifile10 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/TTBar_UL_Truth_nano_2016APV_merged.root"
	
	ifile11 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/ZJet_UL_2016APV.root"
	ifile12 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/ZJet_UL_Truth_2016APV.root"
	
	ifile13 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/WJet_UL_2016APV.root"
	ifile14 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/WJet_UL_Truth_2016APV.root"
	
	ifile15 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/QCD_UL_2016APV.root"
	ifile16 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/QCD_UL_Truth_2016APV.root"
			
	dfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/Wpeak_ParticleNet/Data_UL.root"
	dfile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/Wpeak_ParticleNet/Data_UL_2016APV.root"

	
	
	name = "WpeakTemplates_ParticleNet_2016_combined_NEW"
	RData = Build(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, ifile9, ifile10, ifile11, ifile12, ifile13, ifile14, ifile15, ifile16, dfile1, dfile2, "_v7", 10, 70, 120)
	print("WPeak ParticleNet 2016 Template Plots Finished")
