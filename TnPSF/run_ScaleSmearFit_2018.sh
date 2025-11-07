python3 scalesmear.py -i ../WpeakTemplates_ParticleNet_2018_NEW_test_v3.root  --plot --scale 2.0 --smear 0.5 --year 2018 -o ../WpeakTemplates_ParticleNet_2018_NEW_test_v3_var.root

python3 sf.py --fit single -t ../WpeakTemplates_ParticleNet_2018_NEW_test_v3_var.root -o 2018_ParticleNet_NEW_test_v3 --scale 2.0 --smear 0.5

cd 2018_ParticleNet_NEW_test_v3

source build.sh

combine -M FitDiagnostics --expectSignal 1 -d model_combined.root --cminDefaultMinimizerStrategy 0 --robustFit=1 --saveShapes --saveWithUncertainties --rMin 0.5 --rMax 1.5

python3 ../results.py --year 2018 --scale 2.0 --smear 0.5
python3 ../results.py --year 2018 --scale 2.0 --smear 0.5 --fit "prefit"

cd ../
