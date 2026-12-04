
import subprocess

commands = [
    [
        "python", "-u", "finetune_simple.py",
        "--config", "cifar10.yml",
        "--timesteps", "100",
        "--eta", "0",
        "--ni",
        "--exp", "run/hypothesis2_0",
        "--doc", "benchmark",
        "--skip_type", "quad",
        "--pruning_ratio", "0",
        "--sample",
        "--fid",
        "--image_folder", "samples",
        "--use_pretrained",
        "--seed", "2333",
    ],
    [
        "python", "-u", "finetune_simple.py",
        "--config", "cifar10.yml",
        "--timesteps", "100",
        "--eta", "0",
        "--ni",
        "--exp", "run/hypothesis2_16",
        "--doc", "benchmark",
        "--skip_type", "quad",
        "--pruning_ratio", "0",
        "--sample",
        "--fid",
        "--image_folder", "samples",
        "--restore_from", "run/table4_016_finetuned_retry1/logs/post_training/ckpt_100000.pth",
        "--use_ema",
        "--thr", "0.05",
        "--pruner", "ours",
        "--seed", "2333",
    ],
    [
        "python", "-u", "finetune_simple.py",
        "--config", "cifar10.yml",
        "--timesteps", "100",
        "--eta", "0",
        "--ni",
        "--exp", "run/hypothesis2_44",
        "--doc", "benchmark",
        "--skip_type", "quad",
        "--pruning_ratio", "0",
        "--sample",
        "--fid",
        "--image_folder", "samples",
        "--restore_from", "run/finetune_simple_v2/cifar10_ours_T=0.05.pth/logs/post_training/ckpt_100000.pth",
        "--use_ema",
        "--thr", "0.05",
        "--pruner", "ours",
        "--seed", "2333",
    ],
]

for command in commands:
    print("\nRunning:", " ".join(command), flush=True)
    subprocess.run(command, check=True)
