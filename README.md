# ☕ Coffee Quality Tier Classification with Neural Networks

**BDA500 – Project 2: Neural Network Architectures, Solvers, and Comparative Evaluation**

A deep learning project that builds and compares feed-forward neural networks (MLPs) in PyTorch to classify coffee beans into **Low, Medium, and High** quality tiers using origin and coffee attributes from the Coffee Quality Institute (CQI) database.

| | |
|---|---|
| **Course** | BDA500 – Deep Learning |
| **Weight** | 10% |
| **Team size** | 3 |
| **Report + Notebook due** | Sunday, December 13, 2026, 11:59 PM ET |
| **Individual demo video due** | Sunday, December 13, 2026, 11:59 PM ET |

---

## 👥 Team & Responsibilities

Each member owns one focus area from the assignment's *Team Workload & Parameter Matrix* and tests a distinct set of variables on the same dataset and preprocessing pipeline.

| Member | Role | Focus Area | Variables / Parameters to Test | Expected Deliverable |
|---|---|---|---|---|
| **James Nguyen** | Member 1: Architecture & Capacity | Neural network topology | • Depth: 1 vs. 2 vs. 3 hidden layers<br>• Width: 32 vs. 64 vs. 128 neurons<br>• Activation: ReLU vs. LeakyReLU vs. Tanh | Architecture comparison loss curves and validation accuracy bar chart |
| **Michelle Cong** | Member 2: Optimization & Solvers | Solvers & learning dynamics | • Optimizers: Adam vs. SGD with Momentum vs. RMSprop<br>• Learning rates: 0.0001, 0.001, 0.01<br>• Batch sizes: 32, 64, 256 | Optimizer convergence speed graphs and training time vs. accuracy table |
| **Ei Htoo Khaing** | Member 3: Regularization & Training | Generalization & convergence | • Epochs: 20 vs. 50 vs. 100<br>• Dropout rates: 0.0, 0.2, 0.5<br>• Weight decay (L2): 0.0 vs. 0.01 | Overfitting diagnostic plots and regularization impact report |

**Written Report (4–6 pages):** Ei Htoo Khaing. James and Michelle supply their results, figures and a short write-up of their sections.

> Contributions must be noted in **both** the report and the notebook comments (e.g. `# Contributor: James Nguyen`).

---

## 📊 Dataset

**Coffee Quality Database (CQI)**: sensory scores, processing methods and origin metadata for Arabica and Robusta beans reviewed by Coffee Quality Institute graders.

- Primary: [Coffee Quality Database (CQI) on Kaggle](https://www.kaggle.com/datasets/volpatto/coffee-quality-database-from-cqi)
- Original source (same data, direct CSVs): [jldbc/coffee-quality-database](https://github.com/jldbc/coffee-quality-database): `arabica_data_cleaned.csv` + `robusta_data_cleaned.csv`
- Assignment also lists "Coffee Quality with Locations" on Kaggle as an alternative source

See [`data/README.md`](data/README.md) for download steps and the data dictionary.

### Problem Statement

> **Prediction / Outcome:** Multiclass classification of coffee beans into **Low**, **Medium**, and **High** quality tiers based on origin and coffee features.

- **Task type:** supervised, multiclass classification (3 classes)
- **Target:** `quality_tier` engineered from `Total.Cup.Points` → {Low, Medium, High}
- **Loss:** `CrossEntropyLoss` (with class weights if the tiers are imbalanced)
- **Model family:** feed-forward MLP (PyTorch)

### ✅ Design decisions

1. **Tier cut-offs: equal thirds.** The training scores are split into three groups of about the same size: **Low ≤ 81.67 < Medium ≤ 83.17 < High**. The cut-offs are computed on the training split only.
2. **Target leakage: no sensory scores.** `Total.Cup.Points` is the **sum** of the sensory scores (Aroma, Flavor, Aftertaste, Acidity, Body, Balance, Uniformity, Clean.Cup, Sweetness, Cupper.Points), so none of them are used as inputs. The inputs are moisture, category one and two defects, quakers, altitude, country, region, variety, processing method and color.
3. **Species:** both Arabica and Robusta are kept, but species is not used as an input.
4. **Cleaning:** the one record with a score of 0 is removed, and altitudes of 0 m or below, or above 4,000 m, are treated as missing.

---

## 🗂️ Repository Structure

```
BDA500-Coffee-Quality-Neural-Network/
├── README.md                  ← project overview (this file)
├── CONTRIBUTIONS.md           ← contribution record (deliverable #4)
├── requirements.txt           ← Python dependencies
├── data/
│   ├── README.md              ← download steps + data dictionary (deliverable #3)
│   └── raw/                   ← original CSV (not synthetic)
├── notebooks/
│   └── BDA500_Project2_Coffee_Quality.ipynb  ← combined team notebook, Q1–Q15 + all member experiments (deliverable #1)
├── src/                       ← shared helper code (dataset class, training loop, plotting)
├── results/
│   └── figures/               ← exported plots for the report
├── report/
│   └── README.md              ← report outline, 4–6 pages (deliverable #2)
└── reflections/               ← individual reflections + demo video links (deliverable #5)
    ├── James_Nguyen.md
    ├── Michelle_Cong.md
    └── Ei_Htoo_Khaing.md
```

---

## 📦 Deliverables Checklist

- [ ] **1. Jupyter Notebook**: clearly sectioned, fully executed, all plots inline, contributor names in comments
- [ ] **2. Written Report**: 4–6 pages (PDF/Word): problem statement, methods, results, visuals, interpretation, limitations, monitoring plan
- [ ] **3. Dataset**: original or permitted subset + data dictionary (**not synthetic**)
- [ ] **4. Contribution Record**: each member's work on EDA, preprocessing, models, visuals, interpretation, report writing
- [ ] **5. Individual Demo Video (5 min)** + individual reflection answers (OneDrive / Google Drive / unlisted YouTube link)

### Grading Breakdown

| Area | Weight | Evidence |
|---|---|---|
| Problem framing & data understanding | 10% | Clear supervised objectives; suitable dataset and variables |
| Models & comparison | 20% | Quality checks, visuals, encoding, scaling, missing values, engineered features |
| Reflections | 20% | Required models, cross-validation, tuning, correct metrics |
| Video demo (5 min) | 50% | Explaining interpretation and visuals: model comparison, analysis, reflections |

---

## 📝 Notebook Questions (all members contribute)

### Phase 1: Tensor Preparation & Data Loading
- [ ] **Q1** Tensor shapes & dimensions: convert X and y to tensors; explain shapes before/after
- [ ] **Q2** Custom `Dataset` class + `DataLoader` (batching, shuffling, mini-batches)
- [ ] **Q3** Stratified train/validation/test split; explain why a validation set is needed
- [ ] **Q4** Standardization or min-max scaling; compare one feature before/after; explain why it helps gradient descent
- [ ] **Q5** Class distribution check; weighted sampling or class weights if skewed

### Phase 2: Neural Network Architecture Design
- [ ] **Q6** Manual artificial neuron calculation on one record (weighted sum + bias → ReLU)
- [ ] **Q7** MLP with ≥ 2 hidden layers: layer sizes, trainable parameters, architecture diagram
- [ ] **Q8** Activation comparison: ReLU vs. LeakyReLU vs. Tanh; why linear activations are insufficient *(James)*
- [ ] **Q9** Regularization: Dropout + L2 weight decay, before vs. after *(Ei Htoo)*
- [ ] **Q10** Loss function & optimizer selection + initial learning rates *(Michelle)*

### Phase 3: Training Loop, Optimization & Evaluation
- [ ] **Q11** Single mini-batch forward pass, loss, backprop, weight update
- [ ] **Q12** Track train/val loss & accuracy over 30 epochs; diagnose under/good/over-fit
- [ ] **Q13** EarlyStopping + ModelCheckpoint: best epoch, final val loss, restored weights
- [ ] **Q14** Test-set evaluation: Accuracy, Precision, Recall, F1, Confusion Matrix, ROC-AUC (one-vs-rest)
- [ ] **Q15** Model A (baseline MLP) vs. Model B (enhanced MLP): compare and evaluate generalizability

> Who wrote each question is listed in [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) and at the top of every code cell in the notebook.
>
> **Run the notebook in Google Colab:** [open it from GitHub](https://colab.research.google.com/github/Eihtoo1111/BDA500-Coffee-Quality-Neural-Network/blob/main/notebooks/BDA500_Project2_Coffee_Quality.ipynb), then choose *Runtime > Run all*.

---

## 💭 Individual Reflections (each member answers all 5)

1. **Architectural Capacity:** How did increasing depth and width affect learning complex patterns vs. overfitting? Support with loss curves.
2. **Solvers & Convergence:** Adam vs. SGD with Momentum: which reached an optimal local minimum faster, and why?
3. **Regularization:** Impact of Dropout and L2 weight decay on the train–test accuracy gap.
4. **Multi-Metric Evaluation:** Which metric (Precision, Recall, F1) did the team prioritize for the winning model, and what operational risk does it mitigate?
5. **Ethical & Practical Limitations:** One source of bias or limitation in the dataset, and an ethical guardrail or auditing step for production.

Templates: [`reflections/`](reflections/)

---

## ⚙️ Setup

```bash
git clone https://github.com/Eihtoo1111/BDA500-Coffee-Quality-Neural-Network.git
cd BDA500-Coffee-Quality-Neural-Network
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/BDA500_Project2_Coffee_Quality.ipynb
```

Use a fixed random seed (`SEED = 42`) everywhere so everyone's experiments are comparable.

---

## 🔀 Collaboration Workflow

To avoid notebook merge conflicts, each member works on their own branch and in their own section of the notebook:

| Member | Branch |
|---|---|
| James Nguyen | `james/architecture` |
| Michelle Cong | `michelle/optimization` |
| Ei Htoo Khaing | `eihtoo/regularization` |

1. `git checkout <your-branch>` and `git pull origin main` before you start.
2. Only edit your own section of the notebook (or put your experiments in a separate notebook, e.g. `notebooks/03_regularization_EiHtoo.ipynb`, and merge results into the main notebook at the end).
3. Clear large outputs before committing intermediate work. The **final** notebook must be fully executed.
4. Open a Pull Request into `main` and ask a teammate to review.

---

## 📅 Timeline

| Date | Milestone |
|---|---|
| Dec 1 | Repo set up, roles assigned |
| Dec 4 | Shared preprocessing done (Q1–Q5), tier cut-offs and feature set agreed |
| Dec 8 | Individual experiments finished (parameter matrix) |
| Dec 10 | Notebook merged and fully executed; Model A vs. Model B (Q15) |
| Dec 12 | Report draft, reflections, and demo videos recorded |
| **Dec 13, 11:59 PM ET** | **Final submission** |
