''' Make PDF report for LST results'''
import glob
import os
import sys

from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt
from nilearn.plotting import plot_roi, plot_stat_map, plot_anat


def _session_page(pdf, session_dir):
    session = os.path.basename(session_dir)
    flair_file = f'{session_dir}/FLAIR.nii.gz'
    seg_file = f'{session_dir}/space-flair_seg-lst.nii.gz'
    ann_file = f'{session_dir}/space-flair_desc-annotated_seg-lst.nii.gz'
    title_size = 9
	#annotated_lesion_stats.csv  
	#lesion_stats.csv  

    if not os.path.isfile(flair_file):
        print(f'missing file:{flair_file}')
        return 

    if not os.path.isfile(seg_file):
        print(f'missing file:{seg_file}')
        return 

    # Make a letter paper size figure with 6 plots in 1 column
    print(f'subplots:{session}')
    fig, ax = plt.subplots(6, 1, figsize=(8.5,11))

    # Show ID in title
    fig.suptitle(session)

    # Reduce whitespace
    plt.subplots_adjust(
        left=0.07,
        bottom=0.07,
        right=0.93,
        top=0.93,
        wspace=0.015,
        hspace=0.015,
    )

    # Plot labels on MRI 3-plane
    print(f'plot:1:{session}')
    disp = plot_roi(
        seg_file,
        bg_img=flair_file,
        draw_cross=False,
        axes=ax[1],
        colorbar=False,
        alpha=1.0,
        cmap='gist_rainbow',
    )
    disp.title('LST-AI labels / FLAIR', size=title_size)

    # Get cut coords to use with subsequent plots
    cut_coords = disp.cut_coords

    # Plot MRI only with same 3-plane coords
    print(f'plot:2:{session}')
    disp = plot_anat(
        flair_file,
        draw_cross=False,
        axes=ax[0],
        annotate=True,
        cut_coords=cut_coords,
        threshold='auto',
        colorbar=False,
    )
    disp.title('MRI only', size=title_size)

    # Plot annotated labels on MRI
    print(f'plot:3:{session}')
    disp = plot_roi(
        ann_file,
        bg_img=flair_file,
        draw_cross=False,
        axes=ax[2],
        colorbar=False,
        alpha=1.0,
        cmap='gist_rainbow'
    )
    disp.title('LST-AI annotated labels / FLAIR', size=title_size)

    # Calculate axial slices from midpoint slice
    axial_slices = [
        -60,
        -40,
        -20,
        0,
        20,
        40,
        60,
    ]

    # Plot MRI only axial slices
    print(f'plot:4:{session}')
    disp = plot_anat(
        flair_file,
        draw_cross=False,
        axes=ax[3],
        annotate=True,
        cut_coords=axial_slices,
        threshold='auto',
        display_mode='z',
        colorbar=False,
    )
    disp.title('MRI only', size=title_size)

    # Plot labels on MRI 3-plane
    print(f'plot:5:{session}')
    disp = plot_roi(
        seg_file,
        bg_img=flair_file,
        draw_cross=False,
        display_mode='z',
        axes=ax[4],
        colorbar=False,
        alpha=1.0,
        cut_coords=axial_slices,
        cmap='gist_rainbow',
    )
    disp.title('LST-AI labels / FLAIR', size=title_size)

    # Plot annotated labels on MRI axial slices
    print(f'plot:6:{session}')
    disp = plot_roi(
        ann_file,
        bg_img=flair_file,
        draw_cross=False,
        axes=ax[5],
        colorbar=False,
        alpha=1.0,
        display_mode='z',
        cut_coords=axial_slices,
        cmap='gist_rainbow',
    )
    disp.title('LST-AI annotated labels / FLAIR', size=title_size)

    # Put page number in footer
    print(f'footer:{session}')

    fig.text(0.5, 0.05, f'Page {pdf.get_pagecount() + 1}', ha='center', fontsize=8, color='gray')

    # Finish
    pdf.savefig(fig)
    plt.close(fig)


def make_pdf(input_dir, pdf_file):

    # Find data
    sessions = sorted(os.listdir(input_dir))
    print(f'{sessions=}')

    # Make the PDF
    print('make pdf')
    with PdfPages(pdf_file) as pdf:
        # Page for each
        for s in sessions:
            print(f'session page:{input_dir}:{s}')
            _session_page(pdf, f'{input_dir}/{s}')

    print('PDF complete!')


if __name__ == '__main__':
    input_dir = sys.argv[1]
    pdf_file = sys.argv[2]

    print(f'Making pdf:{pdf_file}:{input_dir=}')
    make_pdf(input_dir, pdf_file)
    print('DONE!')
