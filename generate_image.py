import os
import matplotlib.pyplot as plt

os.makedirs("images", exist_ok=True)
plt.figure(figsize=(6, 3))
plt.text(0.5, 0.5, "CI Pipeline Passing", fontsize=20, ha="center", va="center", color="green", weight="bold")
plt.axis("off")
plt.tight_layout()
plt.savefig("images/ci_pipeline.png")
print("Generated images/ci_pipeline.png")
