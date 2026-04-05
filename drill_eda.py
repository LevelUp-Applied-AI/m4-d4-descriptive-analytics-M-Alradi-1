"""Core Skills Drill — Descriptive Analytics

Compute summary statistics, plot distributions, and create a correlation
heatmap for the sample sales dataset.

Usage:
    python drill_eda.py
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data(file_path):

    df = pd.read_csv(file_path)
    df = df.copy()
    print("Data loaded successfully. First 5 rows:")
    print(df.head())
    return df


def compute_summary(df):
    """Compute summary statistics for all numeric columns.

    Args:
        df: pandas DataFrame with at least some numeric columns

    Returns:
        DataFrame containing count, mean, median, std, min, max
        for each numeric column. Save the result to output/summary.csv.
    """
    # TODO: Compute descriptive statistics (count, mean, median, std, min, max)
    #       for all numeric columns and save to output/summary.csv

    # Select only numeric columns
    numeric_df = df.select_dtypes(include="number")

    # Compute required statistics
    summary = pd.DataFrame({
        "count": numeric_df.count(),
        "mean": numeric_df.mean(),
        "median": numeric_df.median(),
        "std": numeric_df.std(),
        "min": numeric_df.min(),
        "max": numeric_df.max()
    })

    # Transpose so statistics are rows (as usually expected)
    summary = summary.T

    # Save to CSV
    summary.to_csv("output/summary.csv")
    return summary


def plot_distributions(df, columns, output_path):
    """Create a 2x2 subplot figure with histograms for the specified columns.

    Args:
        df: pandas DataFrame
        columns: list of 4 column names to plot (use numeric columns)
        output_path: file path to save the figure (e.g., 'output/distributions.png')

    Returns:
        None — saves the figure to output_path
    """
    # TODO: Create a 2x2 figure with sns.histplot (KDE overlay) for each column
    #       Add titles, labels, and tight layout before saving

    # Create 2x2 subplot layout
    if len(columns) != 4:
        raise ValueError("Exactly 4 columns are required for a 2x2 subplot.")
    
    # Check columns exist
    missing_cols = [col for col in columns if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Columns not found in DataFrame: {missing_cols}")

    # Check columns are numeric
    non_numeric = [col for col in columns if not pd.api.types.is_numeric_dtype(df[col])]
    if non_numeric:
        raise ValueError(f"Columns must be numeric: {non_numeric}")

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    axes = axes.flatten()

    for i, col in enumerate(columns):
        sns.histplot(df[col], kde=True, ax=axes[i])
        axes[i].set_title(f"Distribution of {col}")

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close(fig)


def plot_correlation(df, output_path):
    """Compute Pearson correlation matrix and visualize as a heatmap.

    Args:
        df: pandas DataFrame with numeric columns
        output_path: file path to save the figure (e.g., 'output/correlation.png')

    Returns:
        None — saves the figure to output_path
    """
    # TODO: Compute the correlation matrix for numeric columns and
    #       visualize it as an annotated Seaborn heatmap

    # Select numeric columns only
    numeric_df = df.select_dtypes(include="number")

    # Compute Pearson correlation matrix
    corr_matrix = numeric_df.corr(method="pearson")

    # Create heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(
        corr_matrix,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5
    )

    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def main():
    """Load data, compute summary, and generate all plots.""" 
    # Load the CSV from data/sample_sales.csv
    df = load_data("data/sample_sales.csv")

    # Call compute_summary and save the result
    summary = compute_summary(df)
    print("Summary statistics computed and saved to output/summary.csv:")
    print(summary.head()) 

    # Choosing 4 numeric-friendly columns and call plot_distributions
    # Since we don't have 4 numeric columns, we will create a 'total_price' and 'month' column for plotting

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["month"] = df["date"].dt.month

    df["total_price"] = df["quantity"] * df["unit_price"]

    columns_to_plot = ["quantity", "unit_price", "total_price", "month"]
    plot_distributions(df, columns_to_plot, "output/distributions.png")

    # Call plot_correlation
    plot_correlation(df, "output/correlation.png")


if __name__ == "__main__":
    main()
