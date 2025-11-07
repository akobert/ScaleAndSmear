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

#from future import division

class Build:
	def __init__(self, name, bfile1, bfile2, bfile3, bfile4, bfile5, bfile6, bfile7, bfile8, dfile1):
		gROOT.SetBatch(True)

		#Output Files
		ofile = ROOT.TFile(name + ".root", "RECREATE")
		ofile.cd()


		self.g = TFile(bfile1, "READ")
		
		self.TTBar_p1 = self.g.Get("pass_soft_alt11_r")	
		self.TTBar_f1 = self.g.Get("fail_soft_alt11_r")	
		
		
		self.h = TFile(bfile2, "READ")
		
		self.TTBar_Truth_p1 = self.h.Get("pass_soft_alt11_r")	
		self.TTBar_Truth_f1 = self.h.Get("fail_soft_alt11_r")	
		
		self.i = TFile(bfile3, "READ")
		
		self.ZJet_p1 = self.i.Get("pass_soft_alt11_r")	
		self.ZJet_f1 = self.i.Get("fail_soft_alt11_r")	
		
		
		self.j = TFile(bfile4, "READ")
		
		self.ZJet_Truth_p1 = self.j.Get("pass_soft_alt11_r")	
		self.ZJet_Truth_f1 = self.j.Get("fail_soft_alt11_r")	
		
		self.l = TFile(bfile5 , "READ")
		
		self.WJet_p1 = self.l.Get("pass_soft_alt11_r")	
		self.WJet_f1 = self.l.Get("fail_soft_alt11_r")	
		
		
		self.m = TFile(bfile6, "READ")
		
		self.WJet_Truth_p1 = self.m.Get("pass_soft_alt11_r")	
		self.WJet_Truth_f1 = self.m.Get("fail_soft_alt11_r")	

		self.n = TFile(bfile7, "READ")
		
		self.QCD_p1 = self.n.Get("pass_soft_alt11_r")	
		self.QCD_f1 = self.n.Get("fail_soft_alt11_r")	
		
		
		self.o = TFile(bfile8, "READ")
		
		self.QCD_Truth_p1 = self.o.Get("pass_soft_alt11_r")	
		self.QCD_Truth_f1 = self.o.Get("fail_soft_alt11_r")	

		self.k = TFile(dfile1, "READ")
		
		self.Data_p1 = self.k.Get("pass_soft_alt11_r")	
		self.Data_f1 = self.k.Get("fail_soft_alt11_r")	
		
		#Scale Up QCD for testing
#		self.QCD_p1.Scale(3.0)
#		self.QCD_f1.Scale(3.0)
#		self.QCD_Truth_p1.Scale(3.0)
#		self.QCD_Truth_f1.Scale(3.0)
		
	
		# Create cat1 (no truth matching) and cat2 (truth matched) MC templates
		self.cat1_pass = TH1F("cat1_p", "Thin Passing Retrain Softdrop Mass (Anti-Truth Matching)", 10, 70, 120)
		self.cat1_pass.Add(self.TTBar_p1)
		self.cat1_pass.Add(self.ZJet_p1)
		self.cat1_pass.Add(self.WJet_p1)
		self.cat1_pass.Add(self.QCD_p1)
		
		self.cat1_fail = TH1F("cat1_f", "Thin Failing Retrain Softdrop Mass (Anti-Truth Matching)", 10, 70, 120)
		self.cat1_fail.Add(self.TTBar_f1)
		self.cat1_fail.Add(self.ZJet_f1)
		self.cat1_fail.Add(self.WJet_f1)
		self.cat1_fail.Add(self.QCD_f1)
	
		self.cat2_pass = TH1F("cat2_p", "Thin Passing Retrain Softdrop Mass (Truth Matched)", 10, 70, 120)
		self.cat2_pass.Add(self.TTBar_Truth_p1)
		self.cat2_pass.Add(self.ZJet_Truth_p1)
		self.cat2_pass.Add(self.WJet_Truth_p1)
		self.cat2_pass.Add(self.QCD_Truth_p1)
		
		self.cat2_fail = TH1F("cat2_f", "Thin Failing Retrain Softdrop Mass (Truth Matched)", 10, 70, 120)
		self.cat2_fail.Add(self.TTBar_Truth_f1)
		self.cat2_fail.Add(self.ZJet_Truth_f1)
		self.cat2_fail.Add(self.WJet_Truth_f1)
		self.cat2_fail.Add(self.QCD_Truth_f1)



		
		ofile.WriteObject(self.Data_p1, "data_obs_pass_nominal")
		ofile.WriteObject(self.Data_f1, "data_obs_fail_nominal")
		
#		ofile.WriteObject(self.TTBar_p1, "catp1_pass_nominal")
#		ofile.WriteObject(self.TTBar_f1, "catp1_fail_nominal")
		
#		ofile.WriteObject(self.TTBar_Truth_p1, "catp2_pass_nominal")
#		ofile.WriteObject(self.TTBar_Truth_f1, "catp2_fail_nominal")

		ofile.WriteObject(self.cat1_pass, "catp1_pass_nominal")
		ofile.WriteObject(self.cat1_fail, "catp1_fail_nominal")
		
		ofile.WriteObject(self.cat2_pass, "catp2_pass_nominal")
		ofile.WriteObject(self.cat2_fail, "catp2_fail_nominal")
		
		ofile.Write()
