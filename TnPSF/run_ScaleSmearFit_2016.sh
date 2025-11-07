python3 scalesmear.py -i ../WpeakTemplates_ParticleNet_2016_combined_NEW_v7.root  --plot --scale 2.0 --smear 0.5 --year 2016 -o ../WpeakTemplates_ParticleNet_2016_combined_NEW_v7_var.root

python3 sf.py --fit single -t ../WpeakTemplates_ParticleNet_2016_combined_NEW_v7_var.root -o 2016_combined_ParticleNet_NEW_v7 --scale 2.0 --smear 0.5

cd 2016_combined_ParticleNet_NEW_v7

source build.sh

combine -M FitDiagnostics --expectSignal 1 -d model_combined.root --cminDefaultMinimizerStrategy 0 --robustFit=1 --saveShapes --saveWithUncertainties --rMin 0.5 --rMax 1.5

python3 ../results.py --year 2016_combined --scale 2.0 --smear 0.5
python3 ../results.py --year 2016_combined --scale 2.0 --smear 0.5 --fit "prefit"

cd ../
