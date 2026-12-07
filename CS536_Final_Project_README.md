Seth Jayasena
GitHub account name: SethJayasena
Verified that the original code worked in our Runpod pod by reproducing some results from the original paper. For example, reproduced some 
results from Table 1 in the original paper. Wrote the Python scripts for testing hypotheses 1 and 2 and stored the results for those 
hypotheses. Also calculated the FID scores for hypothesis 1, which required a different command compared to the ones that are in the script for 
running hypothesis 1. Added timers to ddpm_exp/runners/diffusion_simple.py which helped with the hypotheses that used time as an 
evaluation metric. Made the image count configurable so that the model would not always have to use 50,000 sample images. Wrote the abstract, 
methodology, experimental setup, result and discussion sections for hypotheses 1 and 2.


Rachel Lacey
GitHub account name: rlacey2468
Wrote the Python script for Hypothesis 3, which runs the 16\% pruned model at each batch size (16, 32, 64, 128, and 256) one after another. Made 
batch size configurable by updating ddpm_exp/finetune_simple.py. All other settings, such as sampling steps and random seed, were kept the same 
so that only batch size changed. Each run generated 9,984 images, a number that divides evenly by every batch size. Ran the Hypothesis 3 tests on 
the Runpod GPU and recorded the sampling time and throughput for each batch size. Wrote the introduction, background, results and discussion 
sections for hypothesis 3, and references. 