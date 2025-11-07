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

from buildfile_NEW import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/TTBar_UL_nano_2017_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/TTBar_UL_Truth_nano_2017_merged.root"
	
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/ZJet_UL_2017.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/ZJet_UL_Truth_2017.root"
	
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/WJet_UL_2017.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/WJet_UL_Truth_2017.root"
	
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/QCD_UL_2017.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/QCD_UL_Truth_2017.root"
	
	dfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/Wpeak_ParticleNet_Jeff/Data_UL_2017.root"
	
	
	name = "WpeakTemplates_ParticleNet_2017_NEW"
	RData = Build(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, dfile1, "_Jeff_v2", 18, 40, 130)
	print("WPeak Template Plots Finished")
