# Contribution Record

Deliverable #4: each member's work across EDA, preprocessing, models, visuals, interpretation and report writing.

The combined notebook, [`notebooks/BDA500_Project2_Coffee_Quality.ipynb`](notebooks/BDA500_Project2_Coffee_Quality.ipynb), names the contributors at the start of every code cell (`# Contributor: ...`). Code marked **"Ei Htoo Khaing (added during merge)"** was not in any original notebook. It was added to complete the parameter matrix and the assignment questions.

| Member | Role | Original notebook (on their branch) |
|---|---|---|
| James Nguyen | Member 1: Architecture & Capacity | `notebooks/01_architecture_James.ipynb` on `james/architecture` |
| Michelle Cong | Member 2: Optimization & Solvers | `notebooks/02_optimization_Michelle.ipynb` on `michelle/optimization` |
| Ei Htoo Khaing | Member 3: Regularization & Training, notebook merge, written report | `notebooks/03_regularization_EiHtoo.ipynb` on `eihtoo/regularization` |

## Task Table

| Topics / Task | What was done (1–2 lines) | Group Member Responsible |
|---|---|---|
| Data sourcing | Downloaded the CQI Arabica, Robusta and merged CSV files | Michelle Cong |
| EDA and quality checks | Column clean-up, data types, missing values, duplicates, summary table; species check; score and missing-value charts | James Nguyen; Michelle Cong; Ei Htoo Khaing (charts) |
| Leakage and feature choice | Left out taste scores and ID columns; chose 5 numeric and 5 text inputs; altitude check | Michelle Cong (leakage list); James Nguyen (features, altitude) |
| Target and split (Q3) | Equal-thirds Low / Medium / High, stratified 70/15/15 split; cut-offs from training data only; removed the 0 score | James Nguyen; Michelle Cong; Ei Htoo Khaing |
| Preprocessing and scaling (Q4) | Median/"Unknown" filling, standard scaling, one-hot encoding; before/after scaling comparison | James Nguyen; Michelle Cong; Ei Htoo Khaing (comparison) |
| Class balance (Q5) | Group counts per split, class-weight check | James Nguyen; Michelle Cong; Ei Htoo Khaing |
| Tensors and DataLoaders (Q1, Q2) | `CoffeeDataset`, mini-batch DataLoaders, tensor shapes; before/after explanation | James Nguyen; Ei Htoo Khaing (explanation) |
| Artificial neuron (Q6) | Small worked example; step-by-step calculation on a real coffee | James Nguyen; Ei Htoo Khaing |
| MLP architecture (Q7) | `CoffeeMLP` class, parameter count; layer table and diagram | James Nguyen; Michelle Cong; Ei Htoo Khaing (table, diagram) |
| Loss, optimizer, training loop (Q10, Q11) | CrossEntropyLoss, Adam / SGD+momentum / RMSprop, training loop, epoch timing; single mini-batch walk-through | James Nguyen; Michelle Cong; Ei Htoo Khaing |
| Learning curves (Q12) | 30-epoch curves and fit diagnosis for Model A | James Nguyen; Ei Htoo Khaing |
| **Member 1:** Depth × Width × Activation (Q8) | Activation comparison; depth loss-curve and accuracy charts; width tests, 27-setting grid and linear check added during merge | James Nguyen; Michelle Cong; Ei Htoo Khaing (merge additions) |
| **Member 2:** Optimizer × Learning rate × Batch size | Adam vs. SGD convergence charts, training time vs. accuracy chart; three-optimizer comparison incl. RMSprop; learning-rate and batch-size tests added during merge | Michelle Cong; James Nguyen; Ei Htoo Khaing (merge additions) |
| **Member 3:** Epochs × Dropout × Weight decay (Q9) | 18-setting grid with 3 seeds, overfitting charts, before/after regularization | Ei Htoo Khaing |
| Early stopping and checkpoint (Q13) | EarlyStopping and ModelCheckpoint, best-weight restore, Model B | Ei Htoo Khaing; James Nguyen |
| Test evaluation (Q14) | Accuracy, precision, recall, F1, per-group recall, confusion matrix, classification report, ROC-AUC | James Nguyen; Michelle Cong; Ei Htoo Khaing (ROC-AUC) |
| Model A vs. Model B (Q15) | Comparison table; logistic regression and random forest baselines | James Nguyen; Ei Htoo Khaing |
| Notebook merge | Combined the three notebooks into one shared pipeline | Ei Htoo Khaing |
| Repository setup | GitHub repo, README, data dictionary, report outline | Ei Htoo Khaing |
| **Written Report (4–6 pages)** | Problem statement, methods, results, visuals, interpretation, limitations, monitoring plan | **Ei Htoo Khaing** |
| Individual reflections + 5-min demo video | Each member answers the 5 reflections in the report and records a video | Each member (individual) |

*James Nguyen and Michelle Cong also ran early dropout and weight-decay checks. Those checks are in their original notebooks. In the combined notebook they were replaced by the full Member 3 grid.*
