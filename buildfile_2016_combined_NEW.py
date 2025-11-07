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

#Function resizes hist to designated first and last bins (must be greater than and less than original bins respectivly)
#omin=original min, omax=original max, n=original nbins, nmin=new min, nmax=new max, label=new hist label, title=title
def Resize(hist, omin, omax, n, nmin, nmax, label, title):
	bin_width = (omax-omin)/n
	new_bins = int((nmax-nmin)/bin_width) # new bin count
	start = int(1 + (nmin-omin)/bin_width)
	end = int(start + (nmax-nmin)/bin_width)

	new_hist = TH1F(label, title, new_bins, nmin, nmax)
        print("NBins: "+str(new_bins)+" start bin: "+str(start)+" end bin: "+str(end)+" ") 

	j = 1
        for i in range(start, end):
            new_hist.SetBinContent(j, hist.GetBinContent(i))
            new_hist.SetBinError(j, hist.GetBinError(i))
	    j += 1
        return new_hist

class Build:
	def __init__(self, name, bfile1, bfile2, bfile3, bfile4, bfile5, bfile6, bfile7, bfile8, bfile9, bfile10, bfile11, bfile12, bfile13, bfile14, bfile15, bfile16, dfile1, dfile2, tag, bins, low, high):
		gROOT.SetBatch(True)

		#Output Files
		ofile = ROOT.TFile(name + tag + ".root", "RECREATE")
		ofile.cd()
		
		self.cat1_pass = TH1F("cat1_p", "Thin Passing Softdrop Mass (Anti-Truth Matching)", bins, low, high)
		self.cat1_fail = TH1F("cat1_f", "Thin Failing Softdrop Mass (Anti-Truth Matching)", bins, low, high)
		self.cat2_pass = TH1F("cat2_p", "Thin Passing Softdrop Mass (Truth Matched)", bins, low, high)
		self.cat2_fail = TH1F("cat2_f", "Thin Failing Softdrop Mass (Truth Matched)", bins, low, high)
		self.cat_Data_pass = TH1F("Data_p", "Passing Data", bins, low, high)
		self.cat_Data_fail = TH1F("Data_f", "Failing Data", bins, low, high)


		self.g = TFile(bfile1, "READ")
		
		self.TTBar_p1 = self.g.Get("pass_soft")	
		self.TTBar_f1 = self.g.Get("fail_soft")	
		
		
		self.h = TFile(bfile2, "READ")
		
		self.TTBar_Truth_p1 = self.h.Get("pass_soft")	
		self.TTBar_Truth_f1 = self.h.Get("fail_soft")	
		
		self.i = TFile(bfile3, "READ")
		
		self.ZJet_p1 = self.i.Get("pass_soft")	
		self.ZJet_f1 = self.i.Get("fail_soft")	
		
		
		self.j = TFile(bfile4, "READ")
		
		self.ZJet_Truth_p1 = self.j.Get("pass_soft")	
		self.ZJet_Truth_f1 = self.j.Get("fail_soft")	
		
		self.l = TFile(bfile5 , "READ")
		
		self.WJet_p1 = self.l.Get("pass_soft")	
		self.WJet_f1 = self.l.Get("fail_soft")	
		
		
		self.m = TFile(bfile6, "READ")
		
		self.WJet_Truth_p1 = self.m.Get("pass_soft")	
		self.WJet_Truth_f1 = self.m.Get("fail_soft")	

		self.n = TFile(bfile7, "READ")
		
		self.QCD_p1 = self.n.Get("pass_soft")	
		self.QCD_f1 = self.n.Get("fail_soft")	
		
		
		self.o = TFile(bfile8, "READ")
		
		self.QCD_Truth_p1 = self.o.Get("pass_soft")	
		self.QCD_Truth_f1 = self.o.Get("fail_soft")	
		
		self.p = TFile(bfile9, "READ")
		
		self.TTBar_APV_p1 = self.p.Get("pass_soft")	
		self.TTBar_APV_f1 = self.p.Get("fail_soft")	
		
		
		self.q = TFile(bfile10, "READ")
		
		self.TTBar_Truth_APV_p1 = self.q.Get("pass_soft")	
		self.TTBar_Truth_APV_f1 = self.q.Get("fail_soft")	
		
		self.r = TFile(bfile11, "READ")
		
		self.ZJet_APV_p1 = self.r.Get("pass_soft")	
		self.ZJet_APV_f1 = self.r.Get("fail_soft")	
		
		
		self.s = TFile(bfile12, "READ")
		
		self.ZJet_Truth_APV_p1 = self.s.Get("pass_soft")	
		self.ZJet_Truth_APV_f1 = self.s.Get("fail_soft")	
		
		self.t = TFile(bfile13 , "READ")
		
		self.WJet_APV_p1 = self.t.Get("pass_soft")	
		self.WJet_APV_f1 = self.t.Get("fail_soft")	
		
		
		self.u = TFile(bfile14, "READ")
		
		self.WJet_Truth_APV_p1 = self.u.Get("pass_soft")	
		self.WJet_Truth_APV_f1 = self.u.Get("fail_soft")	

		self.v = TFile(bfile15, "READ")
		
		self.QCD_APV_p1 = self.v.Get("pass_soft")	
		self.QCD_APV_f1 = self.v.Get("fail_soft")	
		
		
		self.w = TFile(bfile16, "READ")
		
		self.QCD_Truth_APV_p1 = self.w.Get("pass_soft")	
		self.QCD_Truth_APV_f1 = self.w.Get("fail_soft")	


		self.k = TFile(dfile1, "READ")
		
		self.Data_p1 = self.k.Get("pass_soft")	
		self.Data_f1 = self.k.Get("fail_soft")	
		
		self.x = TFile(dfile2, "READ")
		
		self.Data_APV_p1 = self.x.Get("pass_soft")	
		self.Data_APV_f1 = self.x.Get("fail_soft")	
		
		#Scale Up QCD for testing
#		self.QCD_p1.Scale(3.0)
#		self.QCD_f1.Scale(3.0)
#		self.QCD_Truth_p1.Scale(3.0)
#		self.QCD_Truth_f1.Scale(3.0)
		
	
		# Create cat1 (no truth matching) and cat2 (truth matched) MC templates
#		self.cat1_pass = TH1F("cat1_p", "Thin Passing Softdrop Mass (Anti-Truth Matching)", 10, 70, 120)
#		self.cat1_pass.Add(self.TTBar_p1)
#		self.cat1_pass.Add(self.ZJet_p1)
#		self.cat1_pass.Add(self.WJet_p1)
#		self.cat1_pass.Add(self.QCD_p1)
		self.cat1_pass.Add(Resize(self.TTBar_p1, self.TTBar_p1.GetXaxis().GetXmin(), self.TTBar_p1.GetXaxis().GetXmax(), self.TTBar_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_p_TTBar", "TTBar cat1 Passing"))
		self.cat1_pass.Add(Resize(self.ZJet_p1, self.ZJet_p1.GetXaxis().GetXmin(), self.ZJet_p1.GetXaxis().GetXmax(),self.ZJet_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_p_ZJet", "ZJet cat1 Passing"))
		self.cat1_pass.Add(Resize(self.WJet_p1, self.WJet_p1.GetXaxis().GetXmin(), self.WJet_p1.GetXaxis().GetXmax(),self.WJet_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_p_WJet", "WJet cat1 Passing"))
		self.cat1_pass.Add(Resize(self.QCD_p1, self.QCD_p1.GetXaxis().GetXmin(), self.QCD_p1.GetXaxis().GetXmax(),self.QCD_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_p_QCD", "QCD cat1 Passing"))
		
		self.cat1_pass.Add(Resize(self.TTBar_APV_p1, self.TTBar_APV_p1.GetXaxis().GetXmin(), self.TTBar_APV_p1.GetXaxis().GetXmax(), self.TTBar_APV_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_APV_p_TTBar", "TTBar cat1 Passing"))
		self.cat1_pass.Add(Resize(self.ZJet_APV_p1, self.ZJet_APV_p1.GetXaxis().GetXmin(), self.ZJet_APV_p1.GetXaxis().GetXmax(),self.ZJet_APV_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_APV_p_ZJet", "ZJet cat1 Passing"))
		self.cat1_pass.Add(Resize(self.WJet_APV_p1, self.WJet_APV_p1.GetXaxis().GetXmin(), self.WJet_APV_p1.GetXaxis().GetXmax(),self.WJet_APV_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_APV_p_WJet", "WJet cat1 Passing"))
		self.cat1_pass.Add(Resize(self.QCD_APV_p1, self.QCD_APV_p1.GetXaxis().GetXmin(), self.QCD_APV_p1.GetXaxis().GetXmax(),self.QCD_APV_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "cat1_APV_p_QCD", "QCD cat1 Passing"))
		
#		self.cat1_fail = TH1F("cat1_f", "Thin Failing Softdrop Mass (Anti-Truth Matching)", 10, 70, 120)
#		self.cat1_fail.Add(self.TTBar_f1)
#		self.cat1_fail.Add(self.ZJet_f1)
#		self.cat1_fail.Add(self.WJet_f1)
#		self.cat1_fail.Add(self.QCD_f1)
		self.cat1_fail.Add(Resize(self.TTBar_f1, self.TTBar_f1.GetXaxis().GetXmin(), self.TTBar_f1.GetXaxis().GetXmax(),self.TTBar_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_p_TTBar", "TTBar cat1 Failing"))
		self.cat1_fail.Add(Resize(self.ZJet_f1, self.ZJet_f1.GetXaxis().GetXmin(), self.ZJet_f1.GetXaxis().GetXmax(),self.ZJet_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_p_ZJet", "ZJet cat1 Failing"))
		self.cat1_fail.Add(Resize(self.WJet_f1, self.WJet_f1.GetXaxis().GetXmin(), self.WJet_f1.GetXaxis().GetXmax(),self.WJet_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_p_WJet", "WJet cat1 Failing"))
		self.cat1_fail.Add(Resize(self.QCD_f1, self.QCD_f1.GetXaxis().GetXmin(), self.QCD_f1.GetXaxis().GetXmax(),self.QCD_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_p_QCD", "QCD cat1 Failing"))

		self.cat1_fail.Add(Resize(self.TTBar_APV_f1, self.TTBar_APV_f1.GetXaxis().GetXmin(), self.TTBar_APV_f1.GetXaxis().GetXmax(),self.TTBar_APV_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_APV_p_TTBar", "TTBar cat1 Failing"))
		self.cat1_fail.Add(Resize(self.ZJet_APV_f1, self.ZJet_APV_f1.GetXaxis().GetXmin(), self.ZJet_APV_f1.GetXaxis().GetXmax(),self.ZJet_APV_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_APV_p_ZJet", "ZJet cat1 Failing"))
		self.cat1_fail.Add(Resize(self.WJet_APV_f1, self.WJet_APV_f1.GetXaxis().GetXmin(), self.WJet_APV_f1.GetXaxis().GetXmax(),self.WJet_APV_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_APV_p_WJet", "WJet cat1 Failing"))
		self.cat1_fail.Add(Resize(self.QCD_APV_f1, self.QCD_APV_f1.GetXaxis().GetXmin(), self.QCD_APV_f1.GetXaxis().GetXmax(),self.QCD_APV_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "cat1_APV_p_QCD", "QCD cat1 Failing"))
	
#		self.cat2_pass = TH1F("cat2_p", "Thin Passing Softdrop Mass (Truth Matched)", 10, 70, 120)
#		self.cat2_pass.Add(self.TTBar_Truth_p1)
#		self.cat2_pass.Add(self.ZJet_Truth_p1)
#		self.cat2_pass.Add(self.WJet_Truth_p1)
#		self.cat2_pass.Add(self.QCD_Truth_p1)
		self.cat2_pass.Add(Resize(self.TTBar_Truth_p1, self.TTBar_Truth_p1.GetXaxis().GetXmin(), self.TTBar_Truth_p1.GetXaxis().GetXmax(),self.TTBar_Truth_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_p_TTBar", "TTBar cat2 Passing"))
		self.cat2_pass.Add(Resize(self.ZJet_Truth_p1, self.ZJet_Truth_p1.GetXaxis().GetXmin(), self.ZJet_Truth_p1.GetXaxis().GetXmax(),self.ZJet_Truth_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_p_ZJet", "ZJet cat2 Passing"))
		self.cat2_pass.Add(Resize(self.WJet_Truth_p1, self.WJet_Truth_p1.GetXaxis().GetXmin(), self.WJet_Truth_p1.GetXaxis().GetXmax(),self.WJet_Truth_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_p_WJet", "WJet cat2 Passing"))
		self.cat2_pass.Add(Resize(self.QCD_Truth_p1, self.QCD_Truth_p1.GetXaxis().GetXmin(), self.QCD_Truth_p1.GetXaxis().GetXmax(),self.QCD_Truth_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_p_QCD", "QCD cat2 Passing"))

		self.cat2_pass.Add(Resize(self.TTBar_Truth_APV_p1, self.TTBar_Truth_APV_p1.GetXaxis().GetXmin(), self.TTBar_Truth_APV_p1.GetXaxis().GetXmax(),self.TTBar_Truth_APV_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_APV_p_TTBar", "TTBar cat2 Passing"))
		self.cat2_pass.Add(Resize(self.ZJet_Truth_APV_p1, self.ZJet_Truth_APV_p1.GetXaxis().GetXmin(), self.ZJet_Truth_APV_p1.GetXaxis().GetXmax(),self.ZJet_Truth_APV_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_APV_p_ZJet", "ZJet cat2 Passing"))
		self.cat2_pass.Add(Resize(self.WJet_Truth_APV_p1, self.WJet_Truth_APV_p1.GetXaxis().GetXmin(), self.WJet_Truth_APV_p1.GetXaxis().GetXmax(),self.WJet_Truth_APV_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_APV_p_WJet", "WJet cat2 Passing"))
		self.cat2_pass.Add(Resize(self.QCD_Truth_APV_p1, self.QCD_Truth_APV_p1.GetXaxis().GetXmin(), self.QCD_Truth_APV_p1.GetXaxis().GetXmax(),self.QCD_Truth_APV_p1.GetNbinsX(), self.cat2_pass.GetXaxis().GetXmin(), self.cat2_pass.GetXaxis().GetXmax(), "cat2_APV_p_QCD", "QCD cat2 Passing"))

		
#		self.cat2_fail = TH1F("cat2_f", "Thin Failing Softdrop Mass (Truth Matched)", 10, 70, 120)
#		self.cat2_fail.Add(self.TTBar_Truth_f1)
#		self.cat2_fail.Add(self.ZJet_Truth_f1)
#		self.cat2_fail.Add(self.WJet_Truth_f1)
#		self.cat2_fail.Add(self.QCD_Truth_f1)
		self.cat2_fail.Add(Resize(self.TTBar_Truth_f1, self.TTBar_Truth_f1.GetXaxis().GetXmin(), self.TTBar_Truth_f1.GetXaxis().GetXmax(),self.TTBar_Truth_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_p_TTBar", "TTBar cat2 Failing"))
		self.cat2_fail.Add(Resize(self.ZJet_Truth_f1, self.ZJet_Truth_f1.GetXaxis().GetXmin(), self.ZJet_Truth_f1.GetXaxis().GetXmax(),self.ZJet_Truth_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_p_ZJet", "ZJet cat2 Failing"))
		self.cat2_fail.Add(Resize(self.WJet_Truth_f1, self.WJet_Truth_f1.GetXaxis().GetXmin(), self.WJet_Truth_f1.GetXaxis().GetXmax(),self.WJet_Truth_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_p_WJet", "WJet cat2 Failing"))
		self.cat2_fail.Add(Resize(self.QCD_Truth_f1, self.QCD_Truth_f1.GetXaxis().GetXmin(), self.QCD_Truth_f1.GetXaxis().GetXmax(),self.QCD_Truth_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_p_QCD", "QCD cat2 Failing"))

		self.cat2_fail.Add(Resize(self.TTBar_Truth_APV_f1, self.TTBar_Truth_APV_f1.GetXaxis().GetXmin(), self.TTBar_Truth_APV_f1.GetXaxis().GetXmax(),self.TTBar_Truth_APV_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_APV_p_TTBar", "TTBar cat2 Failing"))
		self.cat2_fail.Add(Resize(self.ZJet_Truth_APV_f1, self.ZJet_Truth_APV_f1.GetXaxis().GetXmin(), self.ZJet_Truth_APV_f1.GetXaxis().GetXmax(),self.ZJet_Truth_APV_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_APV_p_ZJet", "ZJet cat2 Failing"))
		self.cat2_fail.Add(Resize(self.WJet_Truth_APV_f1, self.WJet_Truth_APV_f1.GetXaxis().GetXmin(), self.WJet_Truth_APV_f1.GetXaxis().GetXmax(),self.WJet_Truth_APV_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_APV_p_WJet", "WJet cat2 Failing"))
		self.cat2_fail.Add(Resize(self.QCD_Truth_APV_f1, self.QCD_Truth_APV_f1.GetXaxis().GetXmin(), self.QCD_Truth_APV_f1.GetXaxis().GetXmax(),self.QCD_Truth_APV_f1.GetNbinsX(), self.cat2_fail.GetXaxis().GetXmin(), self.cat2_fail.GetXaxis().GetXmax(), "cat2_APV_p_QCD", "QCD cat2 Failing"))


		# Resize Data to cat1_pass specs
		self.cat_Data_pass.Add(Resize(self.Data_p1, self.Data_p1.GetXaxis().GetXmin(), 200, self.Data_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "data_pass_resize", "Passing Data"))
		self.cat_Data_pass.Add(Resize(self.Data_APV_p1, self.Data_APV_p1.GetXaxis().GetXmin(), 200, self.Data_APV_p1.GetNbinsX(), self.cat1_pass.GetXaxis().GetXmin(), self.cat1_pass.GetXaxis().GetXmax(), "data_APV_pass_resize", "Passing APV Data"))

		self.cat_Data_fail.Add(Resize(self.Data_f1, self.Data_f1.GetXaxis().GetXmin(), 200, self.Data_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "data_fail_resize", "Failing Data"))
		self.cat_Data_fail.Add(Resize(self.Data_APV_f1, self.Data_APV_f1.GetXaxis().GetXmin(), 200, self.Data_APV_f1.GetNbinsX(), self.cat1_fail.GetXaxis().GetXmin(), self.cat1_fail.GetXaxis().GetXmax(), "data_APV_fail_resize", "Failing APV Data"))


		ofile.WriteObject(self.Data_p1, "data_nonAPV_obs_pass_nominal")
		ofile.WriteObject(self.Data_f1, "data_nonAPV_obs_fail_nominal")
		
		ofile.WriteObject(self.Data_APV_p1, "data_APV_obs_pass_nominal")
		ofile.WriteObject(self.Data_APV_f1, "data_APV_obs_fail_nominal")
		
		ofile.WriteObject(self.cat_Data_pass, "data_obs_pass_nominal")
		ofile.WriteObject(self.cat_Data_fail, "data_obs_fail_nominal")
		
#		ofile.WriteObject(self.TTBar_p1, "catp1_pass_nominal")
#		ofile.WriteObject(self.TTBar_f1, "catp1_fail_nominal")
		
#		ofile.WriteObject(self.TTBar_Truth_p1, "catp2_pass_nominal")
#		ofile.WriteObject(self.TTBar_Truth_f1, "catp2_fail_nominal")

		ofile.WriteObject(self.cat1_pass, "catp1_pass_nominal")
		ofile.WriteObject(self.cat1_fail, "catp1_fail_nominal")
		
		ofile.WriteObject(self.cat2_pass, "catp2_pass_nominal")
		ofile.WriteObject(self.cat2_fail, "catp2_fail_nominal")
		
		ofile.Write()
