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
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/TTBar_UL_nano_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/TTBar_UL_Truth_nano_merged.root"
	
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/ZJet_UL.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/ZJet_UL_Truth.root"
	
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/WJet_UL.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/WJet_UL_Truth.root"
	
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/QCD_UL.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/QCD_UL_Truth.root"
	
	dfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet_NEW/Data_UL.root"
	
	
	name = "WpeakTemplates_ParticleNet_2018_NEW"
	RData = Build(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, dfile1, "_test_v3", 10, 70, 120)
	print("WPeak Template Plots Finished")
