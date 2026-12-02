#!/bin/bash -l
#
# =============================================================================
# Climate-Action-GABM — generic Calder (Leeds HPC) launcher
# =============================================================================
#
# WHAT THIS DOES:
#   1. Loads the necessary modules for activating a conda enviornment.
#   2. Starts a vLLM server on a H200 GPU node within an apptainer container. The vLLM server is loaded with the model specified.
#   3. Activates the Climate-Action-GABM conda enviornment.
#   4. Runs the cag Python process passing in command line arguments.
#   5. Saves results.
#   6. Shuts the server down.
#
# If there is insufficient time to complete the simulation but some days have completed, then to process further a new run has to be started to resume the simulation.
#
# HOW TO RUN IT:
#   1. Download the LLM model you want to use.
#   2. Download a vLLM apptainer sif file to use.
#   3. Download Climate-Action-GABM and set up a virtual environment as per the User Guide
# 
# Here is an example command:
# CONDA_ENV_NAME=cag HF_MODEL=Qwen/Qwen3-14B \
# SIF_IMAGE=/flash-calder/users/${USER}/gabm/${VLLM_SIF} \
# sbatch scripts/hpc/calder/run.sh --preset tier1 --exposure-targets committed_minority_15 --days 52 --seed 42
#
# Launcher controls are set through environment variables:
#   CONDA_ENV_NAME (preferred), HF_MODEL, SIF_IMAGE, CAG_WORKING_DIR, OUTDIR.
# Other command-line parameters are passed directly to `python -m cag`.
#
# To restart a run the user must pass --resume and detail the --outdir for example:
# CONDA_ENV_NAME=test-cag HF_MODEL=Qwen/Qwen3-14B \
# SIF_IMAGE=/flash-calder/users/${USER}/gabm/${VLLM_SIF} \
# sbatch scripts/hpc/calder/run.sh --preset tier1 --exposure-targets committed_minority_15 --days 52 --seed 42 --resume --outdir /flash-calder/users/${USER}/gabm/cag_runs/run_4751
#
# The following are Slurm parameters to request resources and direct output
# "LLM-" job-name prefix is wanted for LLM jobs (Research Computing policy).
#SBATCH --job-name=LLM-cag-run
#SBATCH --partition=gpu_hopper
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --gpus-per-node=4
#SBATCH --cpus-per-task=32
#SBATCH --mem=256G
#SBATCH --time=48:00:00
#SBATCH --output=%x_%j.out
#SBATCH --error=%x_%j.err

set -euo pipefail

# set -x causes every command to be echoed into the Slurm output file as it's executed.
set -x

# Guard against deprecated launcher flags. This script now mirrors Aire's
# env-var-first contract.
UNSUPPORTED_LAUNCHER_FLAGS=()
for arg in "$@"; do
  case "$arg" in
    --conda-env|--conda-env=*|--working-dir|--working-dir=*|--sif|--sif=*|--model|--model=*)
      UNSUPPORTED_LAUNCHER_FLAGS+=("$arg")
      ;;
  esac
done
if [[ ${#UNSUPPORTED_LAUNCHER_FLAGS[@]} -gt 0 ]]; then
  echo "ERROR: unsupported launcher flag(s) for scripts/hpc/calder/run.sh: ${UNSUPPORTED_LAUNCHER_FLAGS[*]}" >&2
  echo "       Use environment variables instead:" >&2
  echo "         CONDA_ENV_NAME=<env>   (preferred; CAG_ENV_NAME also supported)" >&2
  echo "         HF_MODEL=<hf/model>" >&2
  echo "         SIF_IMAGE=/path/to/<image>.sif" >&2
  echo "         CAG_WORKING_DIR=/path/to/workdir  (optional)" >&2
  echo "         OUTDIR=/path/to/output            (optional)" >&2
  exit 2
fi

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  VARIABLES_SH="${SLURM_SUBMIT_DIR}/scripts/hpc/calder/variables.sh"
else
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  VARIABLES_SH="${SCRIPT_DIR}/variables.sh"
fi
if [[ ! -r "${VARIABLES_SH}" ]]; then
  echo "ERROR: Unable to locate scripts/hpc/calder/variables.sh (looked for ${VARIABLES_SH})" >&2
  echo "       Submit from the repository root: cd <repo> && sbatch scripts/hpc/calder/run.sh ..." >&2
  exit 1
fi
# shellcheck source=/dev/null
source "${VARIABLES_SH}"

# Default launch settings (override with environment variables).
# Install hf if necessary the download a model
# curl -LsSf https://hf.co/cli/install.sh | bash
# hf download swiss-ai/Apertus-v1.5-8B --local-dir ~/.cache/huggingface/hub/Apertus-v1.5-8B
# hf download swiss-ai/Apertus-v1.5-70B --local-dir ~/.cache/huggingface/hub/Apertus-v1.5-70B
# hf download Qwen/Qwen3-14B --local-dir /scratch-calder/calder-uat/geoagdt/gabm/huggingface/hub/Qwen3-14B

# Obtain sif file:
# apptainer pull apertus15.sif docker://ghcr.io/swiss-ai/vllm_apertus_1.5_release:latest-amd64
# apptainer pull "${VLLM_SIF}" "docker://vllm/vllm-openai:v${VLLM_VERSION}"
WORKING_DIR="${CAG_WORKING_DIR:-${WORKING_DIR:-${DEFAULT_WORKING_DIR}}}"
MODEL_NAME="${HF_MODEL:-Qwen/Qwen3-14B}"
SIF_IMAGE="${SIF_IMAGE:-${WORKING_DIR}/${VLLM_SIF}}"
SEED="42"
CONDA_ENV="${CAG_CONDA_ENV:-${CONDA_ENV_NAME:-${CAG_ENV_NAME:-${DEFAULT_CONDA_ENV}}}}"
CLI_ARGS=("$@")


echo "=== MODEL_NAME ==="
echo "${MODEL_NAME}"

# Load modules
module load calder/hopper
module load cuda/13.3.0
module load nccl/2.29.7-1
module load miniforge3

echo "=== WORKING_DIR ==="
echo "${WORKING_DIR}"

MODEL_DIR="${HF_MODEL_DIR:-${WORKING_DIR}/huggingface/hub/${MODEL_NAME##*/}}"
echo "=== MODEL_DIR ==="
echo "${MODEL_DIR}"
echo "=== SIF_IMAGE ==="
echo "${SIF_IMAGE}"
echo "=== CONDA_ENV ==="
echo "${CONDA_ENV}"

if [[ ! -f "${SIF_IMAGE}" ]]; then
  echo "Error: SIF image not found: ${SIF_IMAGE}" >&2
  exit 1
fi
if [[ ! -d "${MODEL_DIR}" ]]; then
  echo "Error: model directory not found: ${MODEL_DIR}" >&2
  echo "Hint: download model weights to ${WORKING_DIR}/huggingface/hub/<model-dir> or set HF_MODEL_DIR explicitly." >&2
  exit 1
fi

# Avoid PORT collisions rather than setting PORT=8000
PORT=$((10000 + SLURM_JOB_ID % 50000))
echo "=== PORT ==="
echo "${PORT}"

BASE_URL="http://localhost:${PORT}/v1"
REPO_DIR="${SLURM_SUBMIT_DIR}"
cd "${REPO_DIR}"
echo "=== REPO_DIR ==="
echo "${REPO_DIR}"

# Default
OUTDIR="${OUTDIR:-${WORKING_DIR}/cag_runs/run_${SLURM_JOB_ID}}"
OUTDIR_PASSED=false
# Look for --outdir argument without mutating positional parameters.
for ((i=0; i<${#CLI_ARGS[@]}; i++)); do
  if [[ "${CLI_ARGS[$i]}" == "--outdir" ]] && [[ $((i + 1)) -lt ${#CLI_ARGS[@]} ]]; then
    OUTDIR="${CLI_ARGS[$((i + 1))]}"
    OUTDIR_PASSED=true
  fi
done
echo "Using OUTDIR=$OUTDIR"
if ! $OUTDIR_PASSED; then
  mkdir -p "${OUTDIR}"
  echo "Created OUTDIR"
elif [[ -d "$OUTDIR" ]]; then
  echo "Restarting from existing directory: $OUTDIR"
else
  echo "Error: directory does not exist: $OUTDIR"
  exit 1
fi

# Look for --seed argument without mutating positional parameters.
for ((i=0; i<${#CLI_ARGS[@]}; i++)); do
  if [[ "${CLI_ARGS[$i]}" == "--seed" ]] && [[ $((i + 1)) -lt ${#CLI_ARGS[@]} ]]; then
    SEED="${CLI_ARGS[$((i + 1))]}"
  fi
done
echo "Using SEED=$SEED"

export PYTHONUNBUFFERED=1
export APPTAINERENV_PYTHONUNBUFFERED=1
export APPTAINERENV_CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES

echo "=== Node information ==="
echo "=== GPU Information ==="
if command -v nvidia-smi >/dev/null 2>&1; then
  nvidia-smi -L
  GPU_MONITOR_AVAILABLE=1
else
  echo "WARNING: nvidia-smi not found on PATH; skipping GPU telemetry." >&2
  GPU_MONITOR_AVAILABLE=0
fi
echo "=== CPU Information ==="
lscpu | grep "^CPU(s):"
echo "=== Memory Information ==="
free -h

echo "=== Job details ==="
echo "Job ID: $SLURM_JOBID"
echo "Number of GPUs: $SLURM_GPUS_ON_NODE"
echo "Number of CPUs: $SLURM_CPUS_ON_NODE"

echo "=== Start memory logging ==="
MEMORY_LOG="run_${MODEL_NAME##*/}_${SLURM_GPUS_ON_NODE}_${SLURM_JOBID}.log"
echo "MEMORY_LOG: $MEMORY_LOG"
(
while true
do
  date
  if [[ "${GPU_MONITOR_AVAILABLE}" -eq 1 ]]; then
    nvidia-smi --query-gpu=index,memory.used,utilization.gpu \
               --format=csv,noheader
  else
    echo "nvidia-smi unavailable; GPU telemetry skipped."
  fi
  sleep 50
done
) > $MEMORY_LOG &
MONITOR_PID=$!

echo "=== Starting Grace Hopper Production Inference Execution ==="
echo "Assigned Compute Node: $(hostname)"
echo "Visible Slurm GPU Indices: $CUDA_VISIBLE_DEVICES"

echo "=== Start Apptainer ==="

START=$(date +%s)

SERVER_LOG="${OUTDIR}/vllm_server.log"

apptainer exec \
  --cleanenv \
  --nv \
  -B ${WORKING_DIR}:${WORKING_DIR} \
  --env CUDA_HOME=/usr/local/cuda \
  --env CUDACXX=/usr/local/cuda/bin/nvcc \
  --env VLLM_ENABLE_V1_MULTIPROCESSING=0 \
  --env VLLM_BATCH_INVARIANT=1 \
  ${SIF_IMAGE} \
  vllm serve $MODEL_DIR \
  --seed ${SEED} \
  --served-model-name "${MODEL_NAME}" \
  --tensor-parallel-size $SLURM_GPUS_ON_NODE \
  --compilation-config.pass_config.fuse_allreduce_rms=false \
  --chat-template-content-format string \
  --gpu-memory-utilization 0.9 \
  --port "${PORT}" \
  > "${SERVER_LOG}" 2>&1 &

SERVER_PID=$!

# Shutdown
cleanup() {
  kill "${SERVER_PID}" 2>/dev/null || true
  wait "${SERVER_PID}" 2>/dev/null || true
}
trap cleanup EXIT

# Capture exit code of apptainer vllm serve process
EXIT_CODE=$?

END=$(date +%s)

echo "Elapsed: $((END-START)) seconds"

echo "=== End Apptainer ==="
echo "Apptainer exited with code: ${EXIT_CODE}"

echo "=== End memory logging ==="
kill "$MONITOR_PID"


# Activate conda environment
eval "$(conda shell.bash hook)"
conda activate "${CONDA_ENV}"

# Readiness loop
until curl -sf "${BASE_URL}/chat/completions" \
  -H 'Content-Type: application/json' \
  -d "$(python3 -c "
import json
print(json.dumps({
    'model': '${MODEL_NAME}',
    'messages': [{'role': 'user', 'content': 'ping'}],
    'max_tokens': 1
}))
")" >/dev/null 2>&1
do
  sleep 10
done

# Run cag
PYTHONPATH=src python -m cag \
  --provider local \
  --model "${MODEL_NAME}" \
  --base-url "${BASE_URL}" \
  --outdir "${OUTDIR}" \
  "${CLI_ARGS[@]}"
