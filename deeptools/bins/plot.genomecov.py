#!/usr/bin/env python3

import pysam
import numpy as np
import matplotlib.pyplot as plt
import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Plot genome-wide chromosome coverage from BAM"
    )

    parser.add_argument(
        "-b", "--bam",
        required=True,
        help="Input BAM file"
    )

    parser.add_argument(
        "-o", "--output",
        required=True,
        help="Output image file (png/pdf)"
    )

    parser.add_argument(
        "--bin_size",
        type=int,
        default=100000,
        help="Bin size in bp (default: 100000)"
    )

    parser.add_argument(
        "--threads",
        type=int,
        default=4,
        help="Threads for BAM reading"
    )

    return parser.parse_args()


def main():

    args = parse_args()

    bam_file = args.bam
    output_file = args.output
    bin_size = args.bin_size

    bam = pysam.AlignmentFile(
        bam_file,
        "rb",
        threads=args.threads
    )

    # 染色体顺序
    chrom_order = [str(i) for i in range(1, 23)] + ["X", "Y"]

    # 自动兼容 chr1/1 命名
    bam_refs = bam.references

    chrom_map = {}

    for chrom in chrom_order:

        if chrom in bam_refs:
            chrom_map[chrom] = chrom

        elif f"chr{chrom}" in bam_refs:
            chrom_map[chrom] = f"chr{chrom}"

    chrom_cov = {}

    print("Calculating coverage ...")

    for chrom_label, chrom in chrom_map.items():

        length = bam.get_reference_length(chrom)

        n_bins = length // bin_size + 1

        coverage = np.zeros(n_bins)

        for pileupcolumn in bam.pileup(
                chrom,
                0,
                length,
                truncate=True,
                stepper="nofilter"
        ):

            pos = pileupcolumn.pos

            bin_index = pos // bin_size

            if bin_index < n_bins:
                coverage[bin_index] += pileupcolumn.nsegments

        # 平均 coverage
        coverage = coverage / bin_size

        # log2 transform
        coverage = np.log2(coverage + 1)

        chrom_cov[chrom_label] = coverage

        print(f"{chrom_label} done")

    bam.close()

    print("Plotting ...")

    fig, axes = plt.subplots(
        len(chrom_cov),
        1,
        figsize=(16, 1.5 * len(chrom_cov)),
        constrained_layout=True
    )

    if len(chrom_cov) == 1:
        axes = [axes]

    for ax, chrom in zip(axes, chrom_cov.keys()):

        cov = chrom_cov[chrom]

        x = np.arange(len(cov)) * bin_size / 1e6

        ax.fill_between(
            x,
            cov,
            step="mid",
            color="cornflowerblue",
            linewidth=0
        )

        ax.set_ylabel(
            chrom,
            rotation=0,
            labelpad=20,
            fontsize=10,
            va="center"
        )

        ax.set_yticks([])

        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

    axes[-1].set_xlabel("Chromosome Scale (Mb)")

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    print(f"Saved: {output_file}")


if __name__ == "__main__":
    main()
