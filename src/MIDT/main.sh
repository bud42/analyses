pip install --upgrade nilearn

python -u /REPO/src/MIDT/finish_first_level.py /INPUTS /OUTPUTS

python -u /REPO/src/MIDT/run_second_level.py \
/OUTPUTS \
/vast/som/taylorlab/projects/D3/DAX/D3_covariates_2026-12-16.csv

echo "ALL DONE!"
