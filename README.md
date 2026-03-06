# 🧬 Mutagenicity Prediction using Graph Neural Networks

#              [Click here for a live demo](https://mutag-gnn.streamlit.app/)

Predicting whether a molecule is **mutagenic or non-mutagenic** using **[Graph Neural Networks](https://distill.pub/2021/gnn-intro/) (GCN, GIN, GAT)** trained on the **MUTAG dataset**, with an interactive **Streamlit dashboard for molecular visualization and inference**.

---

# 🚀 Project Overview

Mutagenicity refers to the ability of chemical compounds to cause **mutations in DNA**, which may lead to cancer or genetic disorders. Identifying mutagenic compounds early is critical in **drug discovery, toxicology, and environmental safety**.

Traditional laboratory tests such as the **Ames test** are accurate but expensive and time-consuming. Machine learning models, particularly **Graph Neural Networks**, can learn structural patterns from molecular graphs to predict mutagenicity computationally.

In this project, molecules are represented as **graphs**:

- **Nodes → Atoms**
- **Edges → Chemical Bonds**

Three Graph Neural Network architectures were implemented and compared:

- **Graph Convolutional Network (GCN)**
- **Graph Isomorphism Network (GIN)**
- **Graph Attention Network (GAT)**

The best model achieved approximately **89% accuracy** using **10-fold cross-validation**.

---

# 🧪 Dataset

This project uses the **[MUTAG dataset](https://huggingface.co/datasets/graphs-datasets/MUTAG)**, a benchmark dataset commonly used for graph classification tasks.

| Property | Description |
|---------|-------------|
| Dataset | MUTAG |
| Molecules | 188 |
| Classes | Mutagenic / Non-Mutagenic |
| Representation | Molecular Graph |
| Framework | PyTorch Geometric |

Each molecule is represented as:

- **Nodes:** atoms  
- **Edges:** chemical bonds  
- **Node Features:** atom type encodings  

---

# 🧠 Models Implemented

## Graph Convolutional Network (GCN)

GCN aggregates information from neighboring nodes using normalized graph convolutions.

Advantages:

- Efficient
- Simple architecture
- Strong baseline performance

---

## Graph Isomorphism Network (GIN)

GIN uses **learnable MLP aggregation functions**, making it more expressive for distinguishing graph structures.

Advantages:

- High expressive power
- Excellent performance on molecular datasets

---

## Graph Attention Network (GAT)

GAT introduces **attention mechanisms** that learn the importance of neighboring nodes during message passing.

Advantages:

- Adaptive neighbor weighting
- Improved feature learning

---

# 📊 Experimental Results

Models were evaluated using **10-fold cross-validation**.

| Model | Accuracy |
|------|-----------|
| GCN | ~0.76 |
| GAT | ~0.78 |
| GIN | **~0.89 (Best)** |

The **GIN architecture consistently achieved the highest performance**.

---

# ⚙️ Best Model Configuration

| Parameter | Value |
|-----------|------|
| Model | GIN |
| Hidden Dimension | 128 |
| Batch Size | 16 |
| Epochs | 200 |
| Dropout | 0.6 |
| Learning Rate | 0.001 |
| Pooling | Max Pooling |
| Scheduler | Cosine |
| Weight Decay | 0.001 |

---

# 🖥 Streamlit Dashboard

A **Streamlit dashboard** was developed to interact with the trained models and explore molecular graphs.

### Features

- Molecular graph visualization
- MUTAG dataset exploration
- Prediction confidence scores
- SMILES dataset upload for inference
- Experiment result comparison

---

# 📊 Dashboard Pages

### Overview
Displays project summary and best-performing model configuration.

### Experiments
Shows logged experiment runs and model performance comparisons.

### Molecule Explorer
Allows users to:

- Browse molecules from the MUTAG dataset
- Visualize molecular graphs
- Inspect predictions
- View confidence scores

### SMILES Predictor
Users can upload a dataset containing **SMILES strings** to perform mutagenicity predictions on new molecules.

Example dataset format:

```
smiles
CCO
c1ccccc1
CC(=O)OC1=CC=CC=C1C(=O)O
```

---

# 📂 Project Structure

```
mutag-gnn
│
├── app.py
│
├── configs
│   └── base.yaml
│
├── data
│   └── smiles_upload.csv
│
├── experiments
│   ├── experiment_log.csv
│   ├── best_model.pt
│   └── best_result.json
│
├── scripts
│   ├── train.py
│   ├── run_grid.py
│   └── prepare_smiles.py
│
├── src
│   ├── dataset
│   ├── models
│   ├── training
│   └── utils
│
└── README.md
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/mutag-gnn.git
cd mutag-gnn
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🏋️ Training the Models

Run the training pipeline:

```bash
python -m scripts.train --config configs/(gcn/gin/gat).yaml
```

Run grid experiments:

```bash
python -m scripts.run_grid
```

---

# 🚀 Running the Streamlit App

Launch the dashboard:

```bash
streamlit run app.py
```

Then open:

```
http://localhost:8501
```

---

# 🧪 Predicting New Molecules

Upload a **CSV containing SMILES strings** through the Streamlit dashboard.

Example:

```
smiles
CCO
c1ccccc1
CC(=O)OC1=CC=CC=C1C(=O)O
```

The system will:

1. Convert SMILES → molecular graph  
2. Run Graph Neural Network inference  
3. Display mutagenicity prediction and confidence score  

---

# 🔮 Future Work

Possible future improvements include:

- Training on larger toxicity datasets (Tox21, ChEMBL)
- Integrating additional molecular descriptors
- Adding **3D molecular visualization**
- Implementing **explainable GNN predictions**
- Deploying the model as a cloud inference API

---

# 🛠 Technologies Used

- Python  
- PyTorch  
- PyTorch Geometric  
- RDKit  
- Streamlit  
- NetworkX  

---
