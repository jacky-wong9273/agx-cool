#!/bin/bash
# Catalog copy of tank v8.7 on main. Source only. Not a tip.
# Train the live revision from branch train/tank-v8.7, not from main.
#
#SBATCH --job-name=tank-v8.7
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:10:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION tank-v8.7 ========"
echo "main keeps this snapshot as source. It does not train. Use branch train/tank-v8.7." >&2
exit 1
