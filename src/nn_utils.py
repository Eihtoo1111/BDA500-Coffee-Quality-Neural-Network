"""Shared helpers so all three members train models the same way.

Usage in the notebook:
    import sys; sys.path.append("../src")
    from nn_utils import set_seed, CoffeeDataset, build_mlp, train_model
"""
import copy
import random
import time

import numpy as np
import torch
from torch import nn
from torch.utils.data import Dataset

SEED = 42

ACTIVATIONS = {
    "relu": nn.ReLU,
    "leakyrelu": nn.LeakyReLU,
    "tanh": nn.Tanh,
}


def set_seed(seed: int = SEED) -> None:
    """Make experiments reproducible across team members."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


class CoffeeDataset(Dataset):
    """Wraps scaled feature matrix X and integer labels y (0=Low, 1=Medium, 2=High)."""

    def __init__(self, X, y):
        self.X = torch.as_tensor(np.asarray(X), dtype=torch.float32)  # shape (n_samples, n_features)
        self.y = torch.as_tensor(np.asarray(y), dtype=torch.long)     # shape (n_samples,)

    def __len__(self):
        return len(self.y)

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]


def build_mlp(input_dim, hidden_sizes=(64, 64), activation="relu", dropout=0.0, n_classes=3):
    """Feed-forward MLP. hidden_sizes=(64,) is 1 hidden layer, (128,128,128) is 3, etc."""
    act = ACTIVATIONS[activation.lower()]
    layers, prev = [], input_dim
    for h in hidden_sizes:
        layers += [nn.Linear(prev, h), act()]
        if dropout > 0:
            layers.append(nn.Dropout(dropout))
        prev = h
    layers.append(nn.Linear(prev, n_classes))  # raw logits -> use CrossEntropyLoss
    return nn.Sequential(*layers)


def count_params(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


def _run_epoch(model, loader, criterion, optimizer=None):
    training = optimizer is not None
    model.train(training)
    total_loss, correct, n = 0.0, 0, 0
    with torch.set_grad_enabled(training):
        for xb, yb in loader:
            logits = model(xb)
            loss = criterion(logits, yb)
            if training:
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
            total_loss += loss.item() * len(yb)
            correct += (logits.argmax(1) == yb).sum().item()
            n += len(yb)
    return total_loss / n, correct / n


def train_model(model, train_loader, val_loader, optimizer, criterion,
                epochs=30, patience=None, checkpoint_path=None, verbose=False):
    """Train and return a history dict.

    patience=None disables early stopping (Member 3 compares 20/50/100 epochs this way).
    With patience set, the best-validation-loss weights are restored at the end (Q13).
    """
    history = {"train_loss": [], "val_loss": [], "train_acc": [], "val_acc": []}
    best_loss, best_epoch, best_state, wait = float("inf"), 0, None, 0
    start = time.perf_counter()

    for epoch in range(1, epochs + 1):
        tr_loss, tr_acc = _run_epoch(model, train_loader, criterion, optimizer)
        va_loss, va_acc = _run_epoch(model, val_loader, criterion)
        for k, v in zip(history, (tr_loss, va_loss, tr_acc, va_acc)):
            history[k].append(v)
        if verbose:
            print(f"epoch {epoch:3d}  train {tr_loss:.4f}/{tr_acc:.3f}  val {va_loss:.4f}/{va_acc:.3f}")

        if va_loss < best_loss:
            best_loss, best_epoch, wait = va_loss, epoch, 0
            best_state = copy.deepcopy(model.state_dict())
            if checkpoint_path:
                torch.save(best_state, checkpoint_path)
        else:
            wait += 1
            if patience is not None and wait >= patience:
                if verbose:
                    print(f"Early stopping at epoch {epoch}")
                break

    if patience is not None and best_state is not None:
        model.load_state_dict(best_state)

    history.update(best_epoch=best_epoch, best_val_loss=best_loss,
                   train_time_sec=time.perf_counter() - start)
    return history
