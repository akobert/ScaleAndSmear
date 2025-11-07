# W TagAndProbe rhalphalib implementation

### Setup combine and rhalphalib
Follow official combine instruction or setup with `conda` using [this branch](https://github.com/andrzejnovak/HiggsAnalysis-CombinedLimit/tree/root6.22-compat).

Setup [rhalphalib](https://github.com/nsmith-/rhalphalib) and then

```bash
git clone https://github.com/andrzejnovak/TnPSF.git
cd TnPSF
```

### Generate variations 
For each root file generate variations (only matched - catp2)
```bash
python3 scalesmear.py -i ../WpeakTemplates_2017.root  --plot --scale 2.0 --smear 0.5 --year 2017
python3 scalesmear.py -i ../WpeakTemplates_2017_ParticleNet.root  --plot --scale 2.0 --smear 0.5 --year 2017
python3 scalesmear.py -i ../WpeakTemplates_2016_combined.root  --plot --scale 2.0 --smear 0.5 --year 2016
python3 scalesmear.py -i ../WpeakTemplates_2016_ParticleNet_combined.root  --plot --scale 2.0 --smear 0.5 --year 2016

```

### Generate combine/rhalphalib workspace and fit

```bash
python3 sf.py --fit single -t ../WpeakTemplates_2017_var.root -o 2017_alt --scale 2.0 --smear 0.5
python3 sf.py --fit single -t ../WpeakTemplates_2017_ParticleNet_var.root -o 2017_ParticleNet_alt --scale 2.0 --smear 0.5
python3 sf.py --fit single -t ../WpeakTemplates_2016_combined_var.root -o 2016_combined_alt --scale 2.0 --smear 0.5
python3 sf.py --fit single -t ../WpeakTemplates_2016_ParticleNet_combined_var.root -o 2016_ParticleNet_alt --scale 2.0 --smear 0.5

cd FitSingle
```

or for two-cut setup:
```
python3 sf.py --fit double -t templates/ref18/wtemplates_n2cvb_var.root --t2 templates/ref18/wtemplates_cvl_var.root -o FitDouble --scale 2.0 --smear 0.5

cd FitDouble
```
and run the fit
```
combine -M FitDiagnostics --expectSignal 1 -d model_combined.root --cminDefaultMinimizerStrategy 0 --robustFit=1 --saveShapes --saveWithUncertainties --rMin 0.5 --rMax 1.5
```

To make plots from `FitDiagnostics` output, run within the fit folder:
```
python3 ../results.py --year 2017 --scale 2.0 --smear 0.5
python3 ../results.py --year 2016_combined --scale 2.0 --smear 0.5
```

