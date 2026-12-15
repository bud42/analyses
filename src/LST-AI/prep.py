from glob import glob
import os, shutil, sys


def prep(input_dir, output_dir):
    subjects = [x for x in os.listdir(input_dir) if os.path.isdir(f'{input_dir}/{x}')]

    for subj in sorted(subjects):
        subj_dir = f'{output_dir}/{subj}'

        if os.path.exists(subj_dir):
            print(f'Already prepped:{subj_dir}')
            continue

        sessions = [x for x in os.listdir(f'{input_dir}/{subj}') if os.path.isdir(f'{input_dir}/{subj}/{x}')]

        for sess in sorted(sessions):
            sess_dir = f'{output_dir}/{subj}/{sess}'

            try:
                seg_file = glob(f'{input_dir}/{subj}/{sess}/assessors/*/space-flair_seg-lst.nii.gz')[0]
            except:
                print(f'No space-flair_seg-lst.nii.gz found for subject/session:{subj}/{sess}')
                continue

            try:
                ann_file = glob(f'{input_dir}/{subj}/{sess}/assessors/*/space-flair_desc-annotated_seg-lst.nii.gz')[0]
            except:
                print(f'No space-flair_desc-annotated_seg-lst.nii.gz found for subject/session:{subj}/{sess}')
                continue

            try:
                flair_file = glob(f'{input_dir}/{subj}/{sess}/scans/*/*.nii.gz')[0]
            except:
                print(f'No FLAIR found for subject/session:{subj}/{sess}')
                continue

            # Copy
            os.makedirs(sess_dir, exist_ok=True)
            shutil.copy(seg_file, sess_dir)
            shutil.copy(ann_file, sess_dir)
            shutil.copy(flair_file, sess_dir)


if __name__ == '__main__':
    print('Prep')
    input_dir = sys.argv[1]
    output_dir = sys.argv[2]

    prep(input_dir, output_dir)
    print('DONE!')
