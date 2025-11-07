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
	def __init__(self, name, bfile1, bfile2, bfile3, bfile4, bfile5, bfile6, bfile7, bfile8, bfile9, bfile10, bfile11, bfile12, bfile13, bfile14, bfile15, bfile16, dfile1, dfile2):
		gROOT.SetBatch(True)

		#Output Files
		ofile = ROOT.TFile(name + ".root", "RECREATE")
		ofile.cd()


		self.g = TFile(bfile1, "READ")
		
		self.TTBar_p1 = self.g.Get("pass_soft_alt10")	
		self.TTBar_f1 = self.g.Get("fail_soft_alt10")	
		
		
		self.h = TFile(bfile2, "READ")
		
		self.TTBar_Truth_p1 = self.h.Get("pass_soft_alt10")	
		self.TTBar_Truth_f1 = self.h.Get("fail_soft_alt10")	
		
		self.i = TFile(bfile3, "READ")
		
		self.ZJet_p1 = self.i.Get("pass_soft_alt10")	
		self.ZJet_f1 = self.i.Get("fail_soft_alt10")	
		
		
		self.j = TFile(bfile4, "READ")
		
		self.ZJet_Truth_p1 = self.j.Get("pass_soft_alt10")	
		self.ZJet_Truth_f1 = self.j.Get("fail_soft_alt10")	
		
		self.l = TFile(bfile5 , "READ")
		
		self.WJet_p1 = self.l.Get("pass_soft_alt10")	
		self.WJet_f1 = self.l.Get("fail_soft_alt10")	
		
		
		self.m = TFile(bfile6, "READ")
		
		self.WJet_Truth_p1 = self.m.Get("pass_soft_alt10")	
		self.WJet_Truth_f1 = self.m.Get("fail_soft_alt10")	

		self.n = TFile(bfile7, "READ")
		
		self.QCD_p1 = self.n.Get("pass_soft_alt10")	
		self.QCD_f1 = self.n.Get("fail_soft_alt10")	
		
		
		self.o = TFile(bfile8, "READ")
		
		self.QCD_Truth_p1 = self.o.Get("pass_soft_alt10")	
		self.QCD_Truth_f1 = self.o.Get("fail_soft_alt10")	

		self.p = TFile(bfile9, "READ")
		
		self.TTBar_APV_p1 = self.p.Get("pass_soft_alt10")	
		self.TTBar_APV_f1 = self.p.Get("fail_soft_alt10")	
		
		
		self.q = TFile(bfile10, "READ")
		
		self.TTBar_Truth_APV_p1 = self.q.Get("pass_soft_alt10")	
		self.TTBar_Truth_APV_f1 = self.q.Get("fail_soft_alt10")	
		
		self.r = TFile(bfile11, "READ")
		
		self.ZJet_APV_p1 = self.r.Get("pass_soft_alt10")	
		self.ZJet_APV_f1 = self.r.Get("fail_soft_alt10")	
		
		
		self.s = TFile(bfile12, "READ")
		
		self.ZJet_Truth_APV_p1 = self.s.Get("pass_soft_alt10")	
		self.ZJet_Truth_APV_f1 = self.s.Get("fail_soft_alt10")	
		
		self.t = TFile(bfile13 , "READ")
		
		self.WJet_APV_p1 = self.t.Get("pass_soft_alt10")	
		self.WJet_APV_f1 = self.t.Get("fail_soft_alt10")	
		
		
		self.u = TFile(bfile14, "READ")
		
		self.WJet_Truth_APV_p1 = self.u.Get("pass_soft_alt10")	
		self.WJet_Truth_APV_f1 = self.u.Get("fail_soft_alt10")	

		self.v = TFile(bfile15, "READ")
		
		self.QCD_APV_p1 = self.v.Get("pass_soft_alt10")	
		self.QCD_APV_f1 = self.v.Get("fail_soft_alt10")	
		
		
		self.w = TFile(bfile16, "READ")
		
		self.QCD_Truth_APV_p1 = self.w.Get("pass_soft_alt10")	
		self.QCD_Truth_APV_f1 = self.w.Get("fail_soft_alt10")	


		self.k = TFile(dfile1, "READ")
		
		self.Data_p1 = self.k.Get("pass_soft_alt10")	
		self.Data_f1 = self.k.Get("fail_soft_alt10")	
		
		self.x = TFile(dfile2, "READ")
		
		self.Data_APV_p1 = self.x.Get("pass_soft_alt10")	
		self.Data_APV_f1 = self.x.Get("fail_soft_alt10")	
		
		#Scale Up QCD for testing
#		self.QCD_p1.Scale(1.5)
#		self.QCD_f1.Scale(1.5)
#		self.QCD_Truth_p1.Scale(1.5)
#		self.QCD_Truth_f1.Scale(1.5)
		
	
		# Create cat1 (no truth matching) and cat2 (truth matched) MC templates
		self.cat1_pass = TH1F("cat1_p", "Thin Passing Softdrop Mass (Anti-Truth Matching)", 14, 50, 120)
		self.cat1_pass.Add(self.TTBar_p1)
		self.cat1_pass.Add(self.ZJet_p1)
		self.cat1_pass.Add(self.WJet_p1)
		self.cat1_pass.Add(self.QCD_p1)
		self.cat1_pass.Add(self.TTBar_APV_p1)
		self.cat1_pass.Add(self.ZJet_APV_p1)
		self.cat1_pass.Add(self.WJet_APV_p1)
		self.cat1_pass.Add(self.QCD_APV_p1)
		
		self.cat1_fail = TH1F("cat1_f", "Thin Failing Softdrop Mass (Anti-Truth Matching)", 14, 50, 120)
		self.cat1_fail.Add(self.TTBar_f1)
		self.cat1_fail.Add(self.ZJet_f1)
		self.cat1_fail.Add(self.WJet_f1)
		self.cat1_fail.Add(self.QCD_f1)
		self.cat1_fail.Add(self.TTBar_APV_f1)
		self.cat1_fail.Add(self.ZJet_APV_f1)
		self.cat1_fail.Add(self.WJet_APV_f1)
		self.cat1_fail.Add(self.QCD_APV_f1)
	
		self.cat2_pass = TH1F("cat2_p", "Thin Passing Softdrop Mass (Truth Matched)", 14, 50, 120)
		self.cat2_pass.Add(self.TTBar_Truth_p1)
		self.cat2_pass.Add(self.ZJet_Truth_p1)
		self.cat2_pass.Add(self.WJet_Truth_p1)
		self.cat2_pass.Add(self.QCD_Truth_p1)
		self.cat2_pass.Add(self.TTBar_Truth_APV_p1)
		self.cat2_pass.Add(self.ZJet_Truth_APV_p1)
		self.cat2_pass.Add(self.WJet_Truth_APV_p1)
		self.cat2_pass.Add(self.QCD_Truth_APV_p1)
		
		self.cat2_fail = TH1F("cat2_f", "Thin Failing Softdrop Mass (Truth Matched)", 14, 50, 120)
		self.cat2_fail.Add(self.TTBar_Truth_f1)
		self.cat2_fail.Add(self.ZJet_Truth_f1)
		self.cat2_fail.Add(self.WJet_Truth_f1)
		self.cat2_fail.Add(self.QCD_Truth_f1)
		self.cat2_fail.Add(self.TTBar_Truth_APV_f1)
		self.cat2_fail.Add(self.ZJet_Truth_APV_f1)
		self.cat2_fail.Add(self.WJet_Truth_APV_f1)
		self.cat2_fail.Add(self.QCD_Truth_APV_f1)

		self.cat_Data_pass = TH1F("Data_p", "Passing Data", 14, 50, 120)
		self.cat_Data_pass.Add(self.Data_p1)
		self.cat_Data_pass.Add(self.Data_APV_p1)

		self.cat_Data_fail = TH1F("Data_f", "Failing Data", 14, 50, 120)
		self.cat_Data_fail.Add(self.Data_f1)
		self.cat_Data_fail.Add(self.Data_APV_f1)
		
		ofile.WriteObject(self.Data_p1, "data_nonAPV_obs_pass_nominal")
		ofile.WriteObject(self.Data_f1, "data_nonAPV_obs_fail_nominal")
		
		ofile.WriteObject(self.Data_APV_p1, "data_APV_obs_pass_nominal")
		ofile.WriteObject(self.Data_APV_f1, "data_APV_obs_fail_nominal")
		
		ofile.WriteObject(self.cat_Data_pass, "data_obs_pass_nominal")
		ofile.WriteObject(self.cat_Data_fail, "data_obs_fail_nominal")

		ofile.WriteObject(self.cat1_pass, "catp1_pass_nominal")
		ofile.WriteObject(self.cat1_fail, "catp1_fail_nominal")
		
		ofile.WriteObject(self.cat2_pass, "catp2_pass_nominal")
		ofile.WriteObject(self.cat2_fail, "catp2_fail_nominal")
		
		ofile.Write()
