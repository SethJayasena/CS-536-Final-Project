import subprocess

commands = [
    [
        "python", "-u", "fid_score.py",
        "run/fid_stats_cifar10.npz",
        "run/hypothesis1_25/image_samples/fid_50000",
        "--batch-size", "50",
        "--device", "cuda",
    ],
    [
        "python", "-u", "fid_score.py",
        "run/fid_stats_cifar10.npz",
        "run/hypothesis1_50/image_samples/fid_50000",
        "--batch-size", "50",
        "--device", "cuda",
    ],
    [
        "python", "-u", "fid_score.py",
        "run/fid_stats_cifar10.npz",
        "run/hypothesis1_100/image_samples/fid_50000",
        "--batch-size", "50",
        "--device", "cuda",
    ],
    [
        "python", "-u", "fid_score.py",
        "run/fid_stats_cifar10.npz",
        "run/hypothesis1_200/image_samples/fid_50000",
        "--batch-size", "50",
        "--device", "cuda",
    ],
    [
        "python", "-u", "fid_score.py",
        "run/fid_stats_cifar10.npz",
        "run/hypothesis1_400/image_samples/fid_50000",
        "--batch-size", "50",
        "--device", "cuda",
    ],
]

for command in commands:
    print("\nRunning:", " ".join(command), flush=True)
    subprocess.run(command, check=True)