
import subprocess

#for number of samples, use 9984 because it is evenly
#divisible by all five batch sizes, so every 
#run processes exactly the same number of 
#images
commands = [
    [
        "python", "-u", "finetune_simple.py",
        "--config", "cifar10.yml",
        "--timesteps", "100",
        "--eta", "0",
        "--ni",
        "--exp", "run/hypothesis3_bs128",
        "--doc", "throughput_benchmark",
        "--skip_type", "quad",
        "--pruning_ratio", "0",
        "--sample",
        "--fid",
        "--num_samples", "9984",
        "--batch_size", "128",
        "--image_folder", "samples",
        "--restore_from", "run/table4_016_finetuned_retry1/logs/post_training/ckpt_100000.pth",
        "--use_ema",
        "--thr", "0.05",
        "--pruner", "ours",
        "--seed", "2333",
    ],
]

for command in commands:
    print("\nRunning:", " ".join(command), flush=True)
    subprocess.run(command, check=True)
