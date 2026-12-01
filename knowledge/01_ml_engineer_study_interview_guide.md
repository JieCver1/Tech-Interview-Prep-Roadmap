# ML Engineer — Study & Interview Guide

[← Knowledge checklist](README.md) · [Repo home](../README.md)

**Status**: `need check`

> **How to use this guide:**
>
> **Part 1** covers core Machine Learning theory, Deep Learning, Math, Coding from Scratch, and MLOps. 
>
**Part 2** provides concise, 1–2 minute spoken answers for technical interviews. Read the theory, close the notes, speak the answer out loud, and rewrite it **in your own words** inside the `✏️ My additions` boxes. Check off a question only when you can answer it fluently without looking.

---

## 📑 Table of Contents

* **Part 1 — Theory & Architecture Notes**
  * [1. ML Fundamentals & Generalization](#1-ml-fundamentals--generalization)
  * [2. Classical Machine Learning & Tabular Models](#2-classical-machine-learning--tabular-models)
  * [3. Feature Engineering & Data Preprocessing](#3-feature-engineering--data-preprocessing)
  * [4. Evaluation Metrics & Imbalanced Data](#4-evaluation-metrics--imbalanced-data)
  * [5. Deep Learning & Neural Architectures](#5-deep-learning--neural-architectures)
  * [6. Generative Models & Thesis Pitch](#6-generative-models--thesis-pitch)
  * [7. Essential Mathematics for ML](#7-essential-mathematics-for-ml)
  * [8. Coding from Scratch (NumPy & Pandas)](#8-coding-from-scratch-numpy--pandas)
  * [9. MLOps, Deployment & Monitoring](#9-mlops-deployment--monitoring)
  * [10. ML System Design Framework](#10-ml-system-design-framework)
* **Part 2 — Interview Questions & Spoken Answers**
  * [Q&A: ML Fundamentals](#qa-ml-fundamentals)
  * [Q&A: Classical Models & Feature Engineering](#qa-classical-models--feature-engineering)
  * [Q&A: Metrics & Imbalanced Data](#qa-metrics--imbalanced-data)
  * [Q&A: Deep Learning](#qa-deep-learning)
  * [Q&A: Generative Models](#qa-generative-models)
  * [Q&A: Math & Coding Foundations](#qa-math--coding-foundations)
  * [Q&A: MLOps & System Design](#qa-mlops--system-design)

---

# Part 1 — Theory & Architecture Notes

## 1. ML Fundamentals & Generalization

### Bias–Variance Trade-off
For squared error loss, the expected out-of-sample test error decomposes into three components:

$$\mathbb{E}\left[(y - \hat{f}(x))^2\right] = \text{Bias}\left[\hat{f}(x)\right]^2 + \text{Var}\left[\hat{f}(x)\right] + \sigma^2$$

* **Bias (Underfitting):** Error introduced by approximating a complex real-world relationship with an overly simplistic model (high training error, high validation error).
* **Variance (Overfitting):** Sensitivity of the model to small fluctuations in the specific training set (very low training error, high validation error).
* **Irreducible Noise ($\sigma^2$):** Intrinsic randomness in the target variable that no model can eliminate.
* **Concrete Example:** Fitting a polynomial to noisy sinusoidal data. Degree $1$ (linear) $\rightarrow$ high bias. Degree $20$ $\rightarrow$ high variance (interpolates every noisy outlier). Degree $3\text{–}4$ $\rightarrow$ optimal generalization.
* **Modern Nuance (Double Descent):** While classical statistical learning yields a U-shaped test error curve, heavily over-parameterized deep neural networks often enter a *modern interpolating regime* where test error drops again past the interpolation threshold due to implicit regularization from SGD.

### Detecting & Fixing Overfitting
* **Diagnosis:**
  * Divergence between decreasing training loss and rising validation loss on learning curves.
  * Large generalization gap between cross-validation folds and training scores.
* **Remediation Levers:**
  1. **Data-centric (highest leverage):** Collect more training samples, apply domain-preserving data augmentation, remove noisy/leaky features.
  2. **Model complexity:** Reduce depth/width, prune features, switch to a simpler model family.
  3. **Regularization:** $L_1$/$L_2$ penalties (weight decay), Dropout, Label Smoothing, Early Stopping on validation loss.
  4. **Ensembling:** Bagging (Random Forests) or model averaging to directly slash variance.

### Regularization: $L_1$ (Lasso) vs. $L_2$ (Ridge)

| Dimension | $L_1$ Regularization (Lasso) | $L_2$ Regularization (Ridge / Weight Decay) |
| :--- | :--- | :--- |
| **Penalty Term** | $\lambda \sum_{j=1}^p \|w_j\|$ | $\lambda \sum_{j=1}^p w_j^2$ |
| **Effect on Weights** | Drives many weights to **exact zero** $\rightarrow$ sparse models (implicit feature selection) | Shrinks all weights **smoothly toward zero**, rarely reaching exact zero |
| **Geometric & Gradient Intuition** | Constant gradient magnitude ($\lambda \cdot \text{sign}(w_j)$) pushes small weights all the way to $0$; diamond constraint region has sharp corners on axes | Gradient ($2\lambda w_j$) shrinks linearly as $w_j \to 0$; spherical constraint region has no corners |
| **Correlated Features** | Arbitrarily selects one feature and zeroes out the rest | Distributes weights evenly across correlated features |
| **Bayesian Interpretation** | Maximum A Posteriori (MAP) with a **Laplace prior** | MAP with a zero-mean **Gaussian prior** |

* **Elastic Net:** Combines both penalties ($\lambda_1 \|w\|_1 + \lambda_2 \|w\|_2^2$), giving sparsity while handling groups of correlated features stably.

### Data Leakage
Data leakage occurs when information from outside the training set—or information unavailable at inference time—contaminates model training, producing artificially inflated offline metrics that collapse in production.

1. **Preprocessing Leakage:** Fitting scalers, imputers, PCA, or SMOTE on the entire dataset *before* splitting into train and validation/test sets.
   * *Fix:* Wrap all preprocessing steps inside a `scikit-learn` `Pipeline` and fit exclusively on the training fold.
2. **Group / Entity Leakage:** Multiple correlated samples from the same entity appear in both train and test sets (e.g., longitudinal MRI scans from the same patient in ADNI). The model memorizes patient anatomy rather than disease pathology.
   * *Fix:* Always split by entity ID (`GroupKFold` / `StratifiedGroupKFold`).
3. **Temporal & Target Leakage:** Randomly shuffling time-series data (training on future events to predict the past) or including post-outcome proxy features (e.g., `refund_issued` or `account_closed_date` when predicting customer churn).
   * *Fix:* Use strict chronological splits (`TimeSeriesSplit`) and audit the exact timestamp when every feature becomes available in production.

### Cross-Validation Strategy & Choosing $k$
* **Default Choice ($k = 5$ or $10$):** Balances the bias-variance trade-off of the performance estimate against computational cost.
  * *Small $k$ (e.g., $k=3$):* Each fold trains on only $67\%$ of data $\rightarrow$ slightly pessimistic (higher bias) estimate, fast runtime.
  * *Large $k$ (up to Leave-One-Out CV):* Trains on $\approx 100\%$ of data (low bias), but high variance across folds and $k\times$ compute cost.
* **Match Split Type to Data Structure:**
  * `StratifiedKFold`: Classification with imbalanced classes.
  * `GroupKFold`: Grouped entities (patients, users, sessions).
  * `TimeSeriesSplit`: Expanding or rolling window for temporal forecasting.

> ✏️ **My additions:**

---

## 2. Classical Machine Learning & Tabular Models

### Decision Tree Splitting Mechanics
* **Greedy Top-Down Induction (CART):** At each node, evaluate all features $j$ and candidate split thresholds $t$, selecting $(j^*, t^*)$ that maximizes the weighted reduction in node impurity:

$$\Delta I = I(\text{parent}) - \left(\frac{N_{\text{left}}}{N} I(\text{left}) + \frac{N_{\text{right}}}{N} I(\text{right})\right)$$

* **Impurity Criteria:**
  * *Classification — Gini Impurity:* $G = 1 - \sum_{c=1}^C p_c^2$ (computationally faster, no logarithms).
  * *Classification — Shannon Entropy:* $H = -\sum_{c=1}^C p_c \log_2 p_c$ (reduction is called **Information Gain**).
  * *Regression — MSE / Variance:* $I = \frac{1}{N} \sum_{i=1}^N (y_i - \bar{y})^2$.
* **Regularization:** Unconstrained trees grow until leaves are pure (severe overfitting). Control via `max_depth`, `min_samples_leaf`, `min_impurity_decrease`, or post-pruning (cost-complexity pruning).

### Random Forest vs. Gradient Boosted Decision Trees (GBDT)

| Dimension | Random Forest (Bagging) | Gradient Boosting (XGBoost, LightGBM, CatBoost) |
| :--- | :--- | :--- |
| **Core Mechanism** | Trains many deep, independent trees in **parallel** on bootstrap samples + random feature subsets (`max_features`), then averages predictions | Trains shallow trees **sequentially**, where each new tree fits the negative gradient (pseudo-residuals) of the loss function |
| **Primary Error Target** | Reduces **variance** | Reduces **bias** (and variance via learning rate shrinkage) |
| **Sensitivity to Tuning** | Very robust out-of-the-box; hard to overfit by adding more trees | Sensitive to `learning_rate`, `n_estimators`, `max_depth`, and regularization; **will overfit** without early stopping |
| **When to Use** | Fast, reliable tabular baseline; noisy labels; minimal tuning budget | Maximum predictive accuracy on structured/tabular data (industry standard) |

### Logistic Regression
* **Formulation:** Models the log-odds (logit) as a linear function of features:

$$\log\left(\frac{p}{1 - p}\right) = w^\top x + b \implies p = \sigma(z) = \frac{1}{1 + e^{-z}}$$

* **Loss Function:** **Binary Cross-Entropy (Log-Loss)**, derived directly from Maximum Likelihood Estimation (MLE) of a Bernoulli distribution:

$$\mathcal{L}(w) = -\frac{1}{N} \sum_{i=1}^N \left[ y_i \log(p_i) + (1 - y_i)\log(1 - p_i) \right]$$

* **Why Cross-Entropy over MSE?** Combining MSE with a sigmoid produces a non-convex loss surface with flat plateaus (vanishing gradients when predictions are confidently wrong). Cross-entropy is strictly convex in $w$, and its gradient simplifies cleanly to $\nabla_w \mathcal{L} = \frac{1}{N} X^\top (p - y)$.
* **Interpretability:** Exponentiating a weight ($e^{w_j}$) gives the **odds ratio** for a one-unit increase in feature $x_j$.

### Clustering: $k$-Means & Alternatives
* **Lloyd's Algorithm:**
  1. Initialize $k$ centroids using **$k$-means++** (probabilistically spreads initial centroids proportional to squared distance $D(x)^2$).
  2. *Assignment step:* Assign each point to its nearest centroid by Euclidean distance.
  3. *Update step:* Recompute each centroid as the arithmetic mean of its assigned points.
  4. Repeat until assignments converge (minimizes within-cluster sum of squares / inertia).
* **Weaknesses:** Requires specifying $k$ upfront (use Elbow method or Silhouette score); sensitive to initialization (run multiple restarts); assumes spherical, isotropic, equally sized clusters; distorted by unscaled features and outliers.
* **Alternatives:** **Gaussian Mixture Models (GMM)** for soft probabilistic assignments and elliptical clusters; **DBSCAN / HDBSCAN** for arbitrary non-convex shapes and automatic outlier detection.

### Principal Component Analysis (PCA)
* **Mechanism:** Orthogonal linear transformation projecting centered data onto directions of maximum variance—computed via **Singular Value Decomposition (SVD)** of the data matrix $X$ (equivalently, eigenvectors of the covariance matrix $\frac{1}{N}X^\top X$).
* **Critical Rule:** Always **standardize features** (zero mean, unit variance) before PCA; otherwise, features measured on larger numerical scales dominate the first components.
* **Use Cases:** Dimensionality reduction, removing multicollinearity, noise filtering, and 2D/3D exploratory visualization.
* **Limitations:** Captures strictly linear correlations (use **UMAP** or **t-SNE** for non-linear manifold visualization); components lack direct business interpretability; completely unsupervised (ignores target labels $y$).

> ✏️ **My additions:**

---

## 3. Feature Engineering & Data Preprocessing

Strong feature engineering consistently outperforms hyperparameter tuning on tabular problems:

* **Numerical Transformations:**
  * *Scaling:* `StandardScaler` (Z-score) for linear models, SVMs, neural networks, and PCA; `RobustScaler` (median/IQR) when outliers are present; `MinMaxScaler` for bounded inputs. Tree-based models are invariant to monotonic feature scaling.
  * *Skewness:* Apply $\log(1 + x)$ or Box-Cox / Yeo-Johnson transforms to heavy-tailed distributions (e.g., income, transaction counts).
* **Categorical Encoding:**
  * *Low cardinality:* One-Hot Encoding (drop one category for unregularized linear models to avoid dummy variable trap).
  * *High cardinality:* **Out-of-fold Target Encoding** (replace category with smoothed target mean computed strictly inside CV folds to prevent leakage) or learned entity embeddings.
* **Missing Data Handling:**
  * First check *why* data is missing (MCAR, MAR, MNAR). Often missingness itself is predictive—add binary `is_missing` indicator flags alongside median/iterative imputation.

> ✏️ **My additions:**

---

## 4. Evaluation Metrics & Imbalanced Data

### Precision vs. Recall Trade-off
* **Precision** $= \frac{\text{TP}}{\text{TP} + \text{FP}}$: *"Of all instances flagged positive, what fraction were truly positive?"*
  * **Prioritize Precision** when false positives carry high cost: spam filtering (blocking legitimate emails), content moderation bans, executive recommendations.
* **Recall (Sensitivity)** $= \frac{\text{TP}}{\text{TP} + \text{FN}}$: *"Of all actual positive instances, what fraction did the model catch?"*
  * **Prioritize Recall** when false negatives are catastrophic: cancer/disease screening, credit card fraud detection, predictive maintenance for aircraft safety.
* **$F_\beta$ Score:** Harmonic mean weighting recall $\beta$ times as much as precision: $F_\beta = (1 + \beta^2) \frac{\text{Precision} \cdot \text{Recall}}{\beta^2 \cdot \text{Precision} + \text{Recall}}$.

### ROC-AUC vs. PR-AUC on Imbalanced Data
* **ROC Curve (TPR vs. FPR):** Since $\text{FPR} = \frac{\text{FP}}{\text{FP} + \text{TN}}$, when the negative class is massive (e.g., $99\%$ negatives), $\text{TN}$ dominates the denominator. Thousands of false positives barely move FPR, making **ROC-AUC deceptively optimistic** on imbalanced datasets.
* **Precision-Recall Curve (Precision vs. Recall):** Completely ignores $\text{TN}$, directly exposing how many false alarms you incur per true positive.
* **Random Baselines:** A random classifier achieves $\text{ROC-AUC} = 0.50$, whereas its $\text{PR-AUC}$ equals the **positive class prevalence** (e.g., $0.01$ for a $1\%$ fraud rate). Always report **PR-AUC** when the minority class is the primary focus.

### Playbook for Imbalanced Classification
1. **Fix the Metric:** Track PR-AUC, $F_1$, or Recall at a fixed Precision threshold—never raw accuracy.
2. **Stratified Splitting:** Always use `StratifiedKFold` so every fold preserves exact class ratios.
3. **Cost-Sensitive Learning (First Line of Defense):** Pass `class_weight="balanced"` or `scale_pos_weight` in GBDT, or use **Focal Loss** to down-weight easy background examples.
4. **Resampling (Inside CV Folds Only):** Random undersampling of majority class or SMOTE oversampling—strictly inside training folds.
5. **Post-Hoc Threshold Tuning:** Never default to $0.5$. Optimize the probability cutoff on validation predictions to maximize business utility. *Note: If you use class weights or resampling, predicted probabilities are distorted—apply Platt Scaling or Isotonic Regression if calibrated probabilities are required.*

### Regression Metrics: RMSE vs. MAE
* **RMSE** $= \sqrt{\frac{1}{N}\sum (y_i - \hat{y}_i)^2}$: Squares errors before averaging, heavily penalizing large outliers. Optimizing MSE estimates the **conditional mean** $\mathbb{E}[Y|X]$.
* **MAE** $= \frac{1}{N}\sum \|y_i - \hat{y}_i\|$: Linear penalty, robust to outliers, directly interpretable in target units. Optimizing MAE estimates the **conditional median**.
* **Huber Loss:** Quadratic for small errors ($<\delta$) and linear for large errors ($>\delta$), combining smooth gradients near zero with outlier robustness.

> ✏️ **My additions:**

---

## 5. Deep Learning & Neural Architectures

### Backpropagation
Backpropagation is an efficient application of the **multivariate chain rule** using reverse-mode automatic differentiation:
1. **Forward Pass:** Inputs propagate layer by layer to compute predictions and scalar loss $\mathcal{L}$, caching intermediate activations in memory.
2. **Backward Pass:** Starting from $\frac{\partial \mathcal{L}}{\partial \hat{y}}$, gradients flow backward. Each layer multiplies the incoming upstream gradient by its local Jacobian to compute weight gradients ($\frac{\partial \mathcal{L}}{\partial W}$) and passes the input gradient ($\frac{\partial \mathcal{L}}{\partial x}$) to the preceding layer.
3. **Efficiency:** Computing gradients for millions of parameters costs only $\approx 2\times$ the FLOPs of a single forward pass.

### Optimizers: SGD + Momentum vs. Adam / AdamW
* **SGD + Momentum:** Accumulates an exponentially decaying moving average of past gradients to damp oscillations in high-curvature directions. Requires careful learning rate schedules (e.g., cosine annealing with warmup), but often achieves **slightly superior generalization** on computer vision tasks.
* **Adam:** Maintains both the 1st moment (mean of gradients, like momentum) and 2nd moment (uncentered variance of gradients) to adapt learning rates **per parameter**, with bias correction for early steps. Converges rapidly and handles sparse gradients well.
* **AdamW (Industry Standard for Transformers):** Decouples $L_2$ weight decay from the adaptive gradient scaling step, fixing a mathematical flaw in standard Adam where weights with large historical gradients received weaker regularization.

### Normalization Layers: BatchNorm vs. LayerNorm vs. GroupNorm
* **Batch Normalization:** Normalizes activations across the mini-batch `(N, H, W)` per channel, using exponential moving averages at inference (`model.eval()`). Smooths the loss landscape, but **breaks down with small batch sizes** (e.g., batch size $1\text{–}4$ in 3D medical MRI) due to noisy batch statistics.
* **GroupNorm / InstanceNorm:** Normalizes across channel groups within a *single* sample—independent of batch size, making it the standard for 3D medical imaging and object detection.
* **LayerNorm / RMSNorm:** Normalizes across feature dimensions within each token independently—standard for Transformers and sequence models.

### Vanishing & Exploding Gradients
* **Root Cause:** Repeated multiplication of local derivatives across $L$ layers scales gradients exponentially ($\propto \lambda^L$). Saturating activations (sigmoid/tanh) or poorly scaled weight initializations cause gradients to shrink toward zero (vanishing) or blow up to `NaN` (exploding).
* **Architectural Solutions:**
  * Non-saturating activations (**ReLU, GELU, SwiGLU**).
  * Variance-preserving initialization (**He/Kaiming** for ReLU, **Xavier/Glorot** for tanh).
  * **Residual (Skip) Connections:** $y = F(x) + x$ creates an unimpeded identity gradient highway ($\frac{\partial y}{\partial x} = \frac{\partial F}{\partial x} + I$).
  * **Normalization layers** (LayerNorm / BatchNorm) and **Gradient Clipping** (`clip_grad_norm_`) to prevent exploding spikes.

### Architecture Comparison: CNN vs. RNN vs. Transformer

| Architecture | Inductive Bias | Strengths | Weaknesses & Modern Role |
| :--- | :--- | :--- | :--- |
| **CNN** | Spatial locality & translation equivariance (weight sharing) | Sample-efficient on images, 3D volumes (MRI), and spectrograms; $\mathcal{O}(n)$ linear scaling | Limited receptive field without deep stacking; still dominant in medical imaging and edge vision |
| **RNN / LSTM / GRU** | Sequential Markovian state transition | $\mathcal{O}(1)$ memory per step during streaming inference | Sequential bottleneck prevents parallel training; struggles with very long dependencies; largely superseded by Transformers/SSMs |
| **Transformer** | Minimal inductive bias; global all-to-all pairwise attention | Massive training parallelism; captures arbitrary long-range and multimodal interactions | $\mathcal{O}(n^2)$ memory/compute in sequence length; requires large pre-training datasets |

### Scaled Dot-Product Self-Attention (Step by Step)
Given input sequence $X \in \mathbb{R}^{n \times d_{\text{model}}}$:
1. **Linear Projections:** Compute Queries, Keys, and Values: $Q = XW_Q$, $K = XW_K$, $V = XW_V$.
2. **Similarity Scores:** Compute pairwise dot products $S = QK^\top \in \mathbb{R}^{n \times n}$.
3. **Variance Scaling:** Divide by $\sqrt{d_k}$. Without scaling, dot products grow linearly in variance with $d_k$, pushing softmax into extreme regions with tiny gradients.
4. **Optional Masking:** Add $-\infty$ to upper-triangular entries for causal autoregressive decoding (or padding positions).
5. **Softmax & Weighted Sum:**

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}} + M\right)V$$

* **Multi-Head Attention:** Splits $d_{\text{model}}$ into $h$ parallel heads ($d_k = d_{\text{model}}/h$), allowing different heads to attend to distinct syntactic, spatial, or semantic relationships simultaneously, then concatenates and projects via $W_O$.

> ✏️ **My additions:**

---

## 6. Generative Models & Thesis Pitch

### Generative Paradigms: VAE vs. GAN vs. Diffusion

| Paradigm | Generation Mechanism | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **VAE** | Encoder maps $x \to q(z\|x)$; samples $z$ via reparameterization trick; decoder reconstructs $x$. Optimizes ELBO $= \mathbb{E}[\log p(x\|z)] - D_{\text{KL}}(q(z\|x) \,\|\, \mathcal{N}(0,I))$ | Stable training, smooth structured latent space, fast single-pass sampling | Produces **blurry** outputs due to pixel-wise reconstruction loss |
| **GAN** | Min-max adversarial game between Generator $G(z)$ and Discriminator $D(x)$ | Crisp, photorealistic samples; fast single-pass inference | Training instability, **mode collapse**, no tractable likelihood |
| **Diffusion (DDPM / LDM)** | Forward Markov chain gradually adds Gaussian noise over $T$ steps; U-Net / DiT learns to predict noise $\epsilon_\theta(x_t, t)$; generates via iterative denoising | State-of-the-art fidelity **and** mode coverage; stable MSE training; flexible conditioning (Classifier-Free Guidance) | Slow multi-step sampling (mitigated via DDIM, DPM-Solver, consistency distillation) |

* **Latent Diffusion Models (LDM):** Compresses high-dimensional inputs (like 3D brain MRIs) via a pretrained VQ-VAE / KL-autoencoder into a compact latent space before running diffusion—slashing GPU memory and compute by orders of magnitude.

### Mode Collapse in GANs
* **Definition:** The generator discovers a narrow subset of outputs that consistently fool the current discriminator and collapses onto producing only those modes, sacrificing diversity.
* **Mitigations:** Wasserstein loss with gradient penalty (**WGAN-GP**), minibatch discrimination, spectral normalization, or replacing GANs with likelihood-based diffusion models.

### Evaluating Generative Medical Imaging
Never rely on a single metric—combine **distribution fidelity**, **paired accuracy**, and **clinical validity**:
1. **Distribution-Level:** **FID (Fréchet Inception Distance)** measures Wasserstein-2 distance between Gaussians fitted to real and synthetic feature embeddings (lower is better; for 3D MRI, compute slice-wise FID or use a 3D medical backbone like Med3D).
2. **Paired Reconstruction (when follow-up ground truth exists):** **SSIM** (structural similarity), **PSNR**, **MAE**, and **LPIPS** (perceptual similarity).
3. **Downstream Clinical Utility:** Run automated brain segmentation (e.g., SynthSeg / FastSurfer) on generated vs. real follow-up scans and measure volumetric error in key biomarkers (hippocampus, lateral ventricles).

### Thesis Pitch Template (2-Minute & 10-Minute Versions)

**2-Minute Executive Pitch:**
1. **Clinical Problem (20s):** Forecasting longitudinal brain atrophy from structural MRI is critical for Alzheimer's prognosis and clinical trial enrichment, yet acquiring serial follow-up scans is costly and sparse.
2. **Research Gap (20s):** Existing generative progression models condition on a **single baseline MRI**, ignoring rich temporal trajectories from prior patient visits.
3. **Methodology (40s):** I developed a **sequence-aware generative framework** built on [Latent Diffusion / BrLP] that conditions on variable-length patient scan histories alongside clinical covariates (age, sex, diagnosis) to synthesize future 3D MRIs at arbitrary target intervals. Trained on **ADNI and OASIS-3** on the **Karolina EuroHPC supercomputer**.
4. **Validation & Engineering (40s):** Evaluated using strict **subject-level splits** across paired metrics (SSIM, MAE) and downstream regional brain volume accuracy against single-image baselines, achieving [insert key quantitative improvement].

**10-Minute Technical Deep-Dive Checklist:**
* **Data Hygiene:** Skull stripping, affine/non-linear registration to MNI space, intensity normalization, handling missing visits, strict subject-level splits.
* **System Architecture:** 3D Autoencoder compression $\rightarrow$ temporal sequence encoder + cross-attention conditioning inside the 3D diffusion U-Net.
* **HPC & ML Engineering:** Multi-GPU distributed training (`DistributedDataParallel`), mixed precision (`fp16`/`bf16`), SLURM job orchestration, experiment tracking, deterministic seeding.

> ✏️ **My additions:**

---

## 7. Essential Mathematics for ML

### Chain Rule on a 2-Layer Neural Network
Given input $x$, hidden layer $z_1 = W_1 x + b_1$, activation $h = \sigma(z_1)$, output $\hat{y} = W_2 h + b_2$, and loss $\mathcal{L}(\hat{y}, y)$:

$$\begin{aligned}
\delta_2 &= \frac{\partial \mathcal{L}}{\partial \hat{y}} \quad \text{(for MSE: } \hat{y} - y \text{; for Softmax + Cross-Entropy: } p - y\text{)} \\
\frac{\partial \mathcal{L}}{\partial W_2} &= \delta_2 h^\top, \qquad \frac{\partial \mathcal{L}}{\partial b_2} = \delta_2 \\
\delta_1 &= \left(W_2^\top \delta_2\right) \odot \sigma'(z_1) \\
\frac{\partial \mathcal{L}}{\partial W_1} &= \delta_1 x^\top, \qquad \frac{\partial \mathcal{L}}{\partial b_1} = \delta_1
\end{aligned}$$

### Bayes' Theorem & Base-Rate Fallacy

$$P(A \mid B) = \frac{P(B \mid A) P(A)}{P(B)}$$

* **Classic Diagnostic Example:** A disease has $1\%$ prevalence ($P(D)=0.01$). A diagnostic test has $99\%$ sensitivity ($P(+\mid D)=0.99$) and a $5\%$ false-positive rate ($P(+\mid \neg D)=0.05$). If a patient tests positive:

$$P(D \mid +) = \frac{0.99 \times 0.01}{0.99 \times 0.01 + 0.05 \times 0.99} = \frac{0.0099}{0.0594} \approx 16.7\%$$

* **ML Takeaway:** When the positive class prior is rare, even a $99\%$ sensitive classifier produces mostly false positives unless precision is explicitly calibrated.

### Maximum Likelihood Estimation (MLE) vs. MAP
* **MLE:** Finds parameters $\theta$ maximizing the probability of observed data (minimizing negative log-likelihood): $\hat{\theta}_{\text{MLE}} = \arg\max_\theta \sum_{i=1}^N \log P(y_i \mid x_i; \theta)$.
  * Gaussian noise assumption $\iff$ **MSE loss**.
  * Bernoulli/Categorical assumption $\iff$ **Cross-Entropy loss**.
* **MAP (Maximum A Posteriori):** Incorporates a prior distribution $P(\theta)$ via Bayes' rule: $\hat{\theta}_{\text{MAP}} = \arg\max_\theta \left[\sum \log P(y_i \mid x_i; \theta) + \log P(\theta)\right]$, where $\log P(\theta)$ acts as the **regularization penalty**.

### Eigenvalues & Eigenvectors in ML
For a square matrix $A$, $Av = \lambda v$ identifies invariant directions $v$ stretched by scalar $\lambda$:
* **PCA:** Eigenvectors of the covariance matrix give principal axes; eigenvalues equal variance explained along each axis.
* **Optimization & Hessian Conditioning:** Eigenvalues of the Hessian measure loss surface curvature. A large **condition number** ($\lambda_{\max} / \lambda_{\min}$) creates narrow ravines that slow down vanilla gradient descent.
* **Spectral Clustering:** Eigenvectors of the graph Laplacian embed non-convex graph structures into Euclidean space.

> ✏️ **My additions:**

---

## 8. Coding from Scratch (NumPy & Pandas)

> **Interview Practice:** Aim to implement each algorithm cleanly in under 10 minutes while narrating time/space complexity and numerical stability edge cases.

### 1. $k$-Means Clustering (Vectorized NumPy)
```python
import numpy as np

def kmeans(X: np.ndarray, k: int, max_iter: int = 100, seed: int = 42):
    rng = np.random.default_rng(seed)
    # Initialize centroids via random sampling (mention k-means++ in interview)
    centroids = X[rng.choice(len(X), size=k, replace=False)]

    for _ in range(max_iter):
        # Compute (N, k) squared Euclidean distance matrix via broadcasting
        sq_dists = ((X[:, None, :] - centroids[None, :, :]) ** 2).sum(axis=-1)
        labels = sq_dists.argmin(axis=1)

        # Update centroids, guarding against empty clusters
        new_centroids = np.array([
            X[labels == j].mean(axis=0) if np.any(labels == j) else centroids[j]
            for j in range(k)
        ])

        if np.allclose(new_centroids, centroids):
            break
        centroids = new_centroids

    return centroids, labels
```
* **Complexity:** $\mathcal{O}(I \cdot N \cdot k \cdot d)$ where $I$ is iterations. Mention feature scaling and multiple random restarts.

### 2. Logistic Regression with $L_2$ Regularization
```python
import numpy as np

def sigmoid(z: np.ndarray) -> np.ndarray:
    # Clip logits to prevent np.exp overflow
    z = np.clip(z, -500, 500)
    return 1.0 / (1.0 + np.exp(-z))

def fit_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, n_iter: int = 1000, l2: float = 0.01):
    # Prepend bias column of ones
    X_aug = np.c_[np.ones(len(X)), X]
    w = np.zeros(X_aug.shape[1])

    for _ in range(n_iter):
        preds = sigmoid(X_aug @ w)
        # Do not regularize the bias term w[0]
        reg_term = l2 * np.r_[0.0, w[1:]]
        grad = (X_aug.T @ (preds - y)) / len(y) + reg_term
        w -= lr * grad

    return w

def predict_proba(w: np.ndarray, X: np.ndarray) -> np.ndarray:
    X_aug = np.c_[np.ones(len(X)), X]
    return sigmoid(X_aug @ w)
```

### 3. Scaled Dot-Product Attention (NumPy)
```python
import numpy as np

def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    # Subtract max for numerical stability (log-sum-exp trick)
    x_shifted = x - np.max(x, axis=axis, keepdims=True)
    exp_x = np.exp(x_shifted)
    return exp_x / np.sum(exp_x, axis=axis, keepdims=True)

def scaled_dot_product_attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray, mask: np.ndarray | None = None):
    d_k = Q.shape[-1]
    scores = (Q @ K.swapaxes(-1, -2)) / np.sqrt(d_k)  # Shape: (..., seq_q, seq_k)

    if mask is not None:
        # mask: True = valid token, False = masked out
        scores = np.where(mask, scores, -1e9)

    attn_weights = softmax(scores, axis=-1)
    output = attn_weights @ V
    return output, attn_weights

# Example causal mask for sequence length n:
# causal_mask = np.tril(np.ones((n, n), dtype=bool))
```

### 4. Production Pandas Idioms Cheat Sheet
```python
import pandas as pd

# 1. Missing values (fit imputation stats ONLY on train split!)
missing_counts = df.isna().sum()
df["amount"] = df["amount"].fillna(train_median_amount)
df = df.dropna(subset=["target"])

# 2. GroupBy aggregations vs. window transforms
summary = df.groupby("user_id", as_index=False).agg(
    total_spend=("amount", "sum"),
    tx_count=("amount", "count"),
)
# Broadcast group statistic back to original row shape (great for feature engineering)
df["user_avg_spend"] = df.groupby("user_id")["amount"].transform("mean")

# 3. Safe relational joins (always validate cardinality to prevent silent row explosion)
df = df.merge(users_df, on="user_id", how="left", validate="many_to_one")

# 4. Reshaping & vectorized filtering
pivot = df.pivot_table(index="user_id", columns="category", values="amount", aggfunc="sum", fill_value=0)
high_value = df.loc[df["amount"] > 100, ["user_id", "amount"]]
```

> ✏️ **My additions:**

---

## 9. MLOps, Deployment & Monitoring

### End-to-End Train $\rightarrow$ Serve Architecture
1. **Data Ingestion & Validation:** Enforce schema, null-rate, and range assertions (e.g., Great Expectations / Pandera) before training starts.
2. **Unified Feature Pipeline:** Share the exact same transformation code (or Feature Store like Feast) between offline training and online inference to eliminate **training-serving skew**.
3. **Experiment Tracking & Reproducibility:** Log hyperparameters, metrics, git commit SHA, data hash, and environment lockfiles via **MLflow** or **Weights & Biases**.
4. **Automated Evaluation Gate:** Compare candidate model against the current production champion on a held-out golden test set *and* critical data slices (e.g., rare subgroups).
5. **Model Registry & Packaging:** Promote approved artifacts to registry (`Staging` $\rightarrow$ `Production`), package into a reproducible Docker image, and deploy via FastAPI / Triton / TorchServe.
6. **Progressive Rollout:** Use **Shadow Deployment** (mirror live traffic to new model without returning predictions to users) followed by **Canary Rollout** ($5\% \to 25\% \to 100\%$).
7. **Continuous Monitoring & Retraining:** Trigger automated retraining pipelines (Airflow / Kubeflow / Prefect) on schedule or upon drift alerts.

### Versioning Four Pillars of ML Reproducibility
* **Code:** Git commit hashes.
* **Configuration:** Structured YAML configs (Hydra) committed alongside code.
* **Data:** Content-addressed snapshots via **DVC**, **lakeFS**, or **Delta Lake** backed by S3/GCS.
* **Models & Environment:** Pinned Docker images + Model Registry metadata linking every deployed binary back to its exact training dataset and code commit.

### Data Drift vs. Concept Drift

| Type | Mathematical Shift | Real-World Example | Detection Method |
| :--- | :--- | :--- | :--- |
| **Data Drift (Covariate Shift)** | $P(X)$ changes, while $P(y \mid X)$ stays constant | A hospital installs a new MRI scanner with different contrast, or users shift from desktop to mobile | **Unlabeled:** Population Stability Index (**PSI**), Kolmogorov–Smirnov (KS) test, Wasserstein distance, null-rate spikes |
| **Concept Drift** | $P(y \mid X)$ changes for the same inputs $X$ | Fraudsters invent new attack patterns; consumer purchasing shifts during inflation | **Requires Ground-Truth Labels** (often delayed) or short-term proxy metrics (click-through rate, user overrides) |
| **Label Shift (Prior Shift)** | $P(y)$ changes, while $P(X \mid y)$ stays constant | Seasonal flu surge changes disease prevalence | Monitor predicted class distribution $\hat{P}(y)$ and incoming label frequencies |

### Batch vs. Online (Real-Time) Inference

| Dimension | Batch Inference | Online (Real-Time) Inference |
| :--- | :--- | :--- |
| **Execution** | Scheduled jobs (hourly/nightly) writing predictions to a database or cache | Synchronous REST/gRPC API calls returning predictions in $<100\text{ ms}$ |
| **Use Cases** | Churn risk scores, nightly product recommendations, credit risk reports | Payment fraud blocking, search ranking, dynamic pricing, chatbots |
| **Trade-offs** | High throughput, simple scaling, supports heavy ensembles; predictions can go stale | Fresh real-time features and immediate action; strict latency SLAs, autoscaling complexity |

> ✏️ **My additions:**

---

## 10. ML System Design Framework

When asked to design an ML system from scratch in an interview, walk through these **5 structured stages**:
1. **Problem Formulation & Business Metrics:** Clarify the user goal, translate it into an ML task (binary classification, ranking, forecasting), define offline ML metrics (PR-AUC, NDCG) vs. online business KPIs (conversion, fraud loss prevented), and establish latency/throughput SLAs.
2. **Data Pipeline & Labeling Strategy:** Identify data sources, handle cold-start users/items, define labeling strategy (explicit user actions vs. implicit clicks vs. human annotation), and prevent temporal/group leakage.
3. **Feature Engineering & Architecture:** Start with a fast, interpretable baseline (Logistic Regression / LightGBM), then iterate toward deeper architectures (Two-Tower retrieval + Cross-Network ranker). Distinguish batch-precomputed features from real-time streaming features.
4. **Training, Offline Validation & Calibration:** Choose time-based or group splits, handle class imbalance, calibrate predicted probabilities (critical for ad click-through rate or risk scoring), and run slice-based error analysis.
5. **Serving, Rollout & Monitoring:** Design candidate generation $\rightarrow$ scoring $\rightarrow$ business-rule re-ranking, run online A/B tests, and monitor latency, feature drift, and feedback loops.

> ✏️ **My additions:**

---

# Part 2 — Interview Questions & Spoken Answers

> **Interview Delivery Tip:** Structure spoken answers in 60–90 seconds using: **1. Core Definition** $\rightarrow$ **2. Mathematical/Practical Intuition** $\rightarrow$ **3. Real-World Trade-off or Example**.

---

## Q&A: ML Fundamentals

- [ ] **Explain the bias–variance trade-off with a concrete example.**
  > Expected test error breaks down into squared bias, variance, and irreducible noise. Bias is error from overly simplistic assumptions that cause underfitting, while variance is sensitivity to fluctuations in the training set that causes overfitting. For example, fitting a degree-1 linear model to a curved, noisy dataset yields high bias because it misses the underlying trend; fitting a degree-20 polynomial yields high variance because it twists through every noisy point and fails on new data. Increasing model capacity reduces bias at the cost of higher variance, which we balance using regularization, cross-validation, and more data.

- [ ] **How do you detect and fix overfitting in practice?**
  > I detect overfitting by monitoring learning curves—specifically when training loss continues dropping while validation loss plateaus or rises, or when there's a wide gap between training and cross-validation scores. To fix it, I start with data: gathering more examples, applying domain-appropriate augmentation, and auditing for noisy or leaky features. On the modeling side, I simplify the architecture, add $L_1$/$L_2$ weight decay, dropout, or early stopping, and use bagging ensembles like Random Forests to lower variance.

- [ ] **Compare $L_1$ and $L_2$ regularization and explain what each does to the weights.**
  > Both prevent overfitting by adding a penalty on weight magnitudes to the loss function, but they behave very differently. $L_1$, or Lasso, penalizes the sum of absolute weights; because its gradient has a constant magnitude regardless of weight size, it pushes small weights all the way to exact zero, producing sparse models that perform automatic feature selection. $L_2$, or Ridge, penalizes squared weights; its gradient scales linearly with the weight, so it shrinks all weights smoothly toward zero without eliminating them, spreading weight evenly across correlated features.

- [ ] **What is data leakage? Give two concrete examples and how to prevent them.**
  > Data leakage happens when information unavailable at prediction time leaks into training, inflating offline validation metrics while causing failure in production. First, preprocessing leakage: fitting a standard scaler or SMOTE on the entire dataset before splitting into train and test folds; we prevent this by encapsulating all transforms inside a pipeline fit strictly on training folds. Second, group or temporal leakage: in medical imaging, placing different scans from the same patient in both train and test lets the model memorize patient anatomy rather than pathology, which we prevent using subject-level group splits.

- [ ] **How do you choose $k$ and the splitting strategy in $k$-fold cross-validation?**
  > I default to $k = 5$ or $10$ because it balances the bias and variance of the validation estimate against training compute. A very small $k$ trains each fold on significantly less data, giving a pessimistic estimate, whereas Leave-One-Out CV uses nearly all data per fold but has high variance and high runtime. Equally important is matching the split structure to the data: stratified folds for imbalanced classification, group folds when samples share an entity like a patient, and chronological splits for time-series data.

> ✏️ **My additions:**

---

## Q&A: Classical Models & Feature Engineering

- [ ] **How does a decision tree choose its splits?**
  > A decision tree builds top-down greedily: at each node, it evaluates every feature and candidate threshold, choosing the split that maximizes the weighted reduction in node impurity between parent and children. For classification, impurity is measured using Gini impurity or Shannon entropy—where the reduction is called information gain—and for regression, it uses variance or MSE reduction. Because unconstrained trees will split until leaves are pure and overfit, we regularize them with maximum depth, minimum samples per leaf, or pruning.

- [ ] **Compare Random Forest vs. Gradient Boosting: how do they differ and when do you use each?**
  > Both are tree ensembles, but they tackle error differently. Random Forest uses bagging: it trains many deep, independent trees in parallel on bootstrap samples with random feature subsets at each split, averaging their predictions to reduce variance. Gradient Boosting—like XGBoost or LightGBM—trains shallow trees sequentially, where each tree fits the negative gradient, or residuals, of the current ensemble to reduce bias. I use Random Forest as a fast, low-maintenance baseline because it's hard to overfit, and Gradient Boosting with early stopping when I need top accuracy on tabular data.

- [ ] **Why does Logistic Regression use the sigmoid function and binary cross-entropy loss?**
  > Logistic regression models the log-odds of a positive outcome as a linear combination of features; solving for probability naturally yields the sigmoid function, which maps any real logit cleanly into the $(0, 1)$ interval. We train it with binary cross-entropy because it corresponds directly to Maximum Likelihood Estimation under a Bernoulli distribution. Unlike MSE—which becomes non-convex with flat, vanishing-gradient plateaus when paired with a sigmoid—cross-entropy is strictly convex and produces a clean gradient proportional to $(p - y)x$.

- [ ] **How does $k$-means clustering work, and what are its main limitations?**
  > $k$-means alternates between two steps after initializing $k$ centroids, ideally via $k$-means++: assigning each data point to its nearest centroid by Euclidean distance, and updating each centroid to the mean of its assigned points until convergence. Its main weaknesses are that you must specify $k$ upfront, it converges to local minima depending on initialization, it assumes spherical, similarly sized clusters, and it is sensitive to feature scaling and outliers. For non-spherical clusters or noisy data, I prefer GMMs or HDBSCAN.

- [ ] **What does PCA do mathematically, and when should you use it?**
  > PCA finds an orthogonal set of directions—the eigenvectors of the covariance matrix, computed via SVD—that capture the maximum variance in centered data, projecting high-dimensional features onto the top $k$ components. You must standardize features first so large-scale variables don't dominate. I use PCA for dimensionality reduction, removing collinearity, denoising, and visualization, keeping in mind that it captures only linear relationships, ignores target labels, and reduces feature interpretability.

> ✏️ **My additions:**

---

## Q&A: Metrics & Imbalanced Data

- [ ] **Explain Precision vs. Recall and give an example where you prioritize each.**
  > Precision measures what fraction of positive predictions were actually correct, whereas recall measures what fraction of all true positives the model successfully caught. You prioritize recall when missing a positive case has severe consequences—such as cancer screening or fraud detection—even if it causes extra false alarms. Conversely, you prioritize precision when false positives are costly to the user or business, such as spam filtering where blocking an important email is unacceptable, or permanently banning a user account.

- [ ] **Why is PR-AUC preferred over ROC-AUC on heavily imbalanced datasets?**
  > ROC-AUC plots true positive rate against false positive rate, where the denominator is false positives plus true negatives. When negatives make up 99 percent of the dataset, true negatives are massive, so thousands of false positives barely budge the false positive rate and ROC-AUC looks misleadingly high. Precision-Recall AUC ignores true negatives entirely, directly measuring how many false alarms you pay for each true positive—and its random baseline equals the actual positive prevalence rather than 0.5.

- [ ] **What is your step-by-step strategy for handling severe class imbalance?**
  > First, I switch to appropriate evaluation metrics like PR-AUC or $F_1$ and use stratified cross-validation splits. Second, I apply cost-sensitive learning using balanced class weights or focal loss so the optimizer penalizes minority errors more heavily. Third, if needed, I experiment with oversampling or SMOTE strictly inside the training folds to avoid leakage. Finally, I tune the classification threshold on validation predictions to align with business costs, and recalibrate probabilities if resampling distorted them.

- [ ] **Compare RMSE vs. MAE: how do they behave with outliers?**
  > RMSE squares prediction errors before averaging and taking the square root, which means large errors carry disproportionately heavy weight—making RMSE much more sensitive to outliers than MAE, which weights all errors linearly. Theoretically, minimizing MSE estimates the conditional mean, whereas minimizing MAE estimates the conditional median. I use RMSE when large deviations are especially costly, MAE when the data contains noisy outliers or stakeholders want intuitive error units, and Huber loss when I want a smooth compromise between both.

> ✏️ **My additions:**

---

## Q&A: Deep Learning

- [ ] **Explain backpropagation in plain terms.**
  > Backpropagation is an efficient algorithm for computing how every weight in a neural network contributes to the final loss using the chain rule of calculus. During the forward pass, inputs flow through the network to compute the loss while caching intermediate activations. In the backward pass, we start from the loss gradient and move backward layer by layer: each layer multiplies the incoming upstream gradient by its local derivative to compute gradients for its own weights, and passes the gradient down to the previous layer. Reusing intermediate gradients makes computing millions of derivatives roughly as fast as a single forward pass.

- [ ] **When would you choose SGD with Momentum vs. AdamW?**
  > SGD with momentum updates weights using a single global learning rate smoothed by an exponential moving average of past gradients; it requires careful learning rate scheduling, but often generalizes slightly better on convolutional vision architectures. AdamW combines momentum with adaptive per-parameter learning rates based on gradient variance, while decoupling weight decay from the adaptive scaling. Because AdamW converges fast and handles sparse, poorly scaled gradients robustly, it is my default choice for Transformers, NLP, and rapid experimentation.

- [ ] **What does Batch Normalization do, and when does it fail?**
  > Batch Normalization standardizes layer activations across the current mini-batch per channel using batch mean and variance, followed by a learnable scale and shift, while using running averages at inference time. It smooths the optimization landscape and allows higher learning rates. However, it breaks down when batch sizes are very small—such as batch sizes of 1 to 4 in 3D medical imaging—because batch statistics become too noisy. In those cases, I switch to GroupNorm, or LayerNorm for sequence and Transformer models.

- [ ] **What causes vanishing gradients and how do modern architectures solve them?**
  > Vanishing gradients occur during backpropagation when gradients are repeatedly multiplied by local derivatives smaller than one across many layers or time steps, causing updates in early layers to shrink exponentially toward zero—often worsened by saturating activations like sigmoid. Modern networks solve this through non-saturating activations like ReLU or GELU, variance-preserving He or Xavier initialization, normalization layers, and above all residual skip connections, which create an unimpeded identity highway for gradients to flow directly back to early layers.

- [ ] **Compare CNNs, RNNs, and Transformers in terms of inductive bias and use cases.**
  > CNNs bake in spatial locality and translation equivariance via weight sharing, making them sample-efficient and fast on 2D images, 3D volumes like MRI, and spectrograms. RNNs and LSTMs process sequences step by step with a hidden state, which suits low-memory streaming inference but prevents parallel training and struggles over long horizons. Transformers have minimal inductive bias and compute global pairwise attention across all tokens; they scale quadratically with sequence length and need large pre-training datasets, but dominate language, multimodal tasks, and large-scale vision.

- [ ] **Walk through scaled dot-product self-attention step by step.**
  > Given an input sequence, we project each token into Query, Key, and Value vectors using learned weight matrices. We compute raw similarity scores via the dot product $QK^\top$, then divide by $\sqrt{d_k}$ so dot-product variance stays near one and doesn't saturate the softmax. If needed, we apply a causal or padding mask by setting invalid positions to negative infinity, apply softmax across each row to get attention weights summing to one, and multiply those weights by $V$ to produce context-aware token representations.

> ✏️ **My additions:**

---

## Q&A: Generative Models

- [ ] **Compare VAEs, GANs, and Diffusion Models.**
  > VAEs encode inputs into a probabilistic latent distribution and decode samples back, optimizing reconstruction plus a KL divergence penalty; they train stably and have a structured latent space, but tend to produce blurry images. GANs pit a generator against a discriminator in an adversarial game, yielding sharp, single-pass samples, though they suffer from training instability and mode collapse. Diffusion models iteratively add Gaussian noise in a forward process and train a network to denoise step by step; they achieve the highest fidelity and diversity, especially when run in a compressed latent space, at the cost of slower multi-step sampling.

- [ ] **What is mode collapse in GANs and how do you mitigate it?**
  > Mode collapse happens when the generator finds a few specific outputs that consistently fool the discriminator and collapses onto producing only those, sacrificing sample diversity—for example, generating only a couple of digits from MNIST. It occurs because the generator only optimizes to beat the current discriminator rather than cover the entire data distribution. We mitigate it using Wasserstein loss with gradient penalty, minibatch discrimination, spectral normalization, or by switching to likelihood-based diffusion models.

- [ ] **How do you evaluate generated medical images?**
  > Because no single metric captures both realism and clinical accuracy, I evaluate across three levels. At the distribution level, I use FID—adapted to 3D via slice-wise features or a medical backbone—to measure fidelity and diversity. When paired ground-truth follow-up scans exist, I compute structural and perceptual metrics like SSIM, MAE, and LPIPS. Most importantly, for clinical validity, I run automated segmentation on generated versus real scans to verify volumetric accuracy of anatomical structures like the hippocampus.

- [ ] **Give me the 2-minute pitch for your thesis.**
  > Forecasting how a patient's brain changes over time from MRI is valuable for Alzheimer's prognosis and clinical trials, yet longitudinal scans are expensive and sparse. Most existing generative approaches predict a future scan from a single baseline image, ignoring the patient's prior history. In my thesis, I built a sequence-aware latent diffusion model conditioned on a patient's previous MRI sequence and clinical covariates to synthesize follow-up 3D brain scans at target time points, trained on ADNI and OASIS-3 on the Karolina supercomputer. Using strict subject-level splits, we evaluate both image fidelity and downstream anatomical volume accuracy against single-image baselines.

> ✏️ **My additions:**

---

## Q&A: Math & Coding Foundations

- [ ] **Explain Bayes' theorem with an intuitive example.**
  > Bayes' theorem updates our prior belief about an event after observing new evidence: posterior equals likelihood times prior divided by marginal evidence. For instance, suppose a rare disease affects 1 percent of people, and a test has 99 percent sensitivity and a 5 percent false-positive rate. Even if you test positive, the actual probability of having the disease is only about 17 percent because the 5 percent false positives across the 99 percent healthy population outnumber the true positives—a critical intuition when dealing with imbalanced classes.

- [ ] **What is Maximum Likelihood Estimation and how does it relate to loss functions?**
  > Maximum Likelihood Estimation finds the model parameters that maximize the probability of observing the training data, which in practice we do by minimizing the negative log-likelihood for numerical stability. Most standard ML loss functions are actually MLE under specific noise assumptions: assuming Gaussian target noise yields Mean Squared Error, while assuming a Bernoulli or categorical distribution yields Cross-Entropy loss. Adding a prior over the weights turns MLE into MAP estimation, where the log-prior becomes our $L_1$ or $L_2$ regularization term.

- [ ] **Where do eigenvalues and eigenvectors show up in Machine Learning?**
  > An eigenvector of a matrix is a direction that only gets stretched by its eigenvalue under transformation rather than rotated. In ML, eigenvectors of the covariance matrix form the principal axes in PCA, with eigenvalues measuring variance along each axis. In optimization, eigenvalues of the Hessian describe loss curvature—a huge ratio between largest and smallest eigenvalues slows down gradient descent. They also underpin spectral clustering via the graph Laplacian and govern gradient stability in recurrent networks.

> ✏️ **My additions:**

---

## Q&A: MLOps & System Design

- [ ] **Walk through an end-to-end ML training-to-serving pipeline.**
  > I start with automated data ingestion and schema/distribution validation checks. Next, feature transformations live in a shared library or feature store so training and serving run identical code, preventing training-serving skew. Training runs are config-driven and logged in MLflow with exact git and data versions. Before promotion, an automated evaluation gate checks overall metrics and critical data slices against the production model. Approved models are registered, containerized with Docker, rolled out via shadow or canary deployment, and continuously monitored for latency, drift, and feedback loops.

- [ ] **How do you version data, code, and models for full reproducibility?**
  > To ensure any production prediction can be traced back and reproduced, I version four components together: code via Git commits, hyperparameters via YAML configs committed with the code, datasets via content-addressed hashes in DVC or Delta Lake backed by object storage, and trained model binaries in a model registry that records the exact git SHA, data snapshot hash, metrics, and pinned Docker environment.

- [ ] **Explain Data Drift vs. Concept Drift and how you monitor them.**
  > Data drift, or covariate shift, happens when the input distribution $P(X)$ changes while the underlying relationship $P(y \mid X)$ stays fixed—such as deploying an imaging model on a new scanner with different brightness. Concept drift occurs when $P(y \mid X)$ itself changes—such as fraudsters adapting their tactics so the same features now indicate fraud. Data drift can be monitored immediately without labels using PSI, KS tests, or null-rate alerts on incoming features, whereas detecting concept drift requires tracking true performance once ground-truth labels arrive, supplemented by short-term proxy metrics.

- [ ] **Compare Batch Inference vs. Online Inference.**
  > Batch inference runs on a schedule—say nightly—scoring millions of records and storing results in a database for fast lookup; it's simple, cost-effective, and supports heavy models, ideal for churn scores or nightly recommendations, though predictions can become stale. Online inference computes predictions synchronously per API request in milliseconds; it uses fresh real-time features for use cases like payment fraud detection or search ranking, at the cost of stricter latency SLAs and autoscaling complexity.

> ✏️ **My additions:**
```

### Summary of Improvements
1. **Page-1 Clickable Table of Contents:** Added a full Markdown index on the first page linking directly to all 10 theory modules and 7 Q&A sections.
2. **Expanded Theory Coverage (Part 1):**
   * Added **Section 3 (Feature Engineering & Data Preprocessing)** covering scaling rules, skewness transforms, out-of-fold target encoding, and missing-data indicator patterns.
   * Added **Section 10 (ML System Design Framework)** outlining the 5-step whiteboard architecture approach (Metrics $\rightarrow$ Data $\rightarrow$ Features/Baselines $\rightarrow$ Validation/Calibration $\rightarrow$ Serving/Monitoring).
   * Enriched existing sections with **Double Descent**, **Huber Loss**, **GroupNorm/LayerNorm**, **AdamW decoupled weight decay**, **clipping/numerical stability** in the NumPy snippets, and **Label Shift**.
3. **Complete Part 2 (Spoken Q&A):** Converted every prompt from your original checklist into a polished, 60–90 second spoken interview answer organized cleanly by topic so both your AI Engineer and ML Engineer guides share the exact same study workflow.