

---

# 🖼️ Parallel and Distributed Image Processing — PDC Mid Lab

**Student:** Esha Alvi (SP23-BAI-015)
**Course:** Parallel and Distributed Computing
**University:** COMSATS Lahore
**Environment:** Python (myenv) — CPU-based (no GPU/CUDA)
**Dataset:** 94 images (Cats 🐱, Dogs 🐶, Flowers 🌸, Cars 🚗)
**Task:** Resize (128×128) + Add Watermark “© esha”

---

## ⚙️ Overview

This project demonstrates **sequential**, **parallel**, and **simulated distributed** image processing in Python.
It performs identical operations — resizing and watermarking — across different execution models to compare performance and CPU utilization.

---

## 📊 Performance Comparison

| Method      | Workers / Nodes | Time (s) | Speedup |
| ----------- | --------------- | -------- | ------- |
| Sequential  | 1 worker        | 5.67     | 1.00x   |
| Parallel    | 2 workers       | 3.54     | 1.60x   |
| Parallel    | 4 workers       | 1.26     | 4.50x   |
| Parallel    | 8 workers       | 0.64     | 8.86x   |
| Distributed | 2 nodes         | 3.53     | 1.56x   |

---

## 🏆 Best Number of Workers

The best performance was achieved using **8 parallel workers**, which processed 94 images in **0.64 seconds** — a speedup of **8.86×** over sequential execution.
This is because 8 workers fully utilized all available CPU cores, allowing independent image tasks (resizing and watermarking) to run simultaneously.
Beyond 8, further scaling would not significantly improve performance due to CPU thread limits and I/O overhead.

---

## 💬 Discussion

Parallelism improved performance by distributing independent image processing tasks across multiple CPU cores.
Each image can be resized and watermarked independently, making this workload **embarrassingly parallel** — ideal for multiprocessing.
As a result, total runtime decreased drastically as more workers were used.

However, some **bottlenecks still exist**:

* **Disk I/O Delays:** Reading/writing many image files creates latency.
* **Context Switching:** More workers increase process management overhead.
* **Memory Bandwidth:** Multiple parallel reads/writes can saturate memory throughput.
* **Distributed Overhead:** In the simulated distributed setup, inter-process communication slightly slowed execution.

Overall, parallel processing achieved the best performance on a single machine, while the distributed simulation demonstrated scalability potential for larger, real-world systems such as render farms or cloud-based AI pipelines.

---

## 📂 Project Structure

```
sp23-bai-015pdcmidlab/
│
├── sequential_process.py        # Sequential version
├── parallel_process.py          # Parallel version (multiprocessing)
├── distributed_process.py       # Simulated distributed version
│
├── output_seq/                  # Sequentially processed images
├── output_parallel/             # Parallel processed images
├── output_distributed/          # Distributed processed images
│
├── comparison.png               # Original vs Processed comparison
├── speedup_graph.png            # Speedup visualization
└── README.md                    # Report + Documentation
```

---

## 🚀 How to Run

```bash
# Activate environment
source myenv/bin/activate

# Run Sequential Processing
python3 sequential_process.py

# Run Parallel Processing
python3 parallel_process.py

# Run Distributed Simulation
python3 distributed_process.py
```

---

## 🧩 Libraries Used

* `multiprocessing`
* `concurrent.futures`
* `Pillow (PIL)`
* `matplotlib`
* `os`, `time`, `random`

---

## 🏁 Conclusion

| Approach              | Efficiency  | Summary                             |
| --------------------- | ----------- | ----------------------------------- |
| Sequential            | ❌ Slowest   | Baseline single-core processing     |
| Parallel (8 Workers)  | ✅ Fastest   | Best CPU utilization and throughput |
| Distributed (2 Nodes) | ⚙️ Moderate | Demonstrated scalability simulation |

Parallel execution was the most effective in reducing computation time, while distributed simulation showed how workload can be balanced across multiple logical nodes in larger-scale systems.

---

## 🏫 Credits

Developed by **Esha Alvi (SP23-BAI-015)**
**Department of Artificial Intelligence — COMSATS University Lahore**

---

