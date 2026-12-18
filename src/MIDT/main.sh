python -u /REPO/src/MIDT/finish_first_level.py /INPUTS /OUTPUTS

python -u /REPO/src/MIDT/run_second_level.py \
/OUTPUTS \
"~/DAXROOTDIR/projects/D3/DAX/subjects.tsv" \
"~/DAXROOTDIR/projects/D3/DAX/D3 Cytokines CRP raw Z Scores.xlsx"

echo "ALL DONE!"
