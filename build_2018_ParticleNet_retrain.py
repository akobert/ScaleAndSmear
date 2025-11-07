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

from buildfile_2018_retrain import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/TTBar_UL_nano_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/TTBar_UL_Truth_nano_merged.root"
	
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/ZJet_UL.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/ZJet_UL_Truth.root"
	
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/WJet_UL.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/WJet_UL_Truth.root"
	
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/QCD_UL.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/QCD_UL_Truth.root"
	
	dfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/Wpeak_ParticleNet/Data_UL.root"
	
	
	name = "WpeakTemplates_ParticleNet_2018_retrain"
	RData = Build(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, dfile1)
	print("WPeak (Retrain) Template Plots Finished")
