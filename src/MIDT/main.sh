pip install --upgrade nilearn

python -u /REPO/src/MIDT/finish_first_level.py /INPUTS /OUTPUTS

python -u /REPO/src/MIDT/run_second_level.py /OUTPUTS /INPUTS/covariates.csv

echo "ALL DONE!"
