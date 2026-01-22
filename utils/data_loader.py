"""
Data loading and transformation utilities.
"""
import pandas as pd
import numpy as np
import streamlit as st
import os


@st.cache_data
def load_data():
    """Load the prostate dataset from file."""
    # Try relative path first, then absolute path
    file_path = "prostate.txt"
    if not os.path.exists(file_path):
        file_path = "C:\\Users\\peraz\\Documents\\ISEP\\A1\\S1\\IF.1105-Data\\DataScience\\Prostate\\prostate.txt"

    return pd.read_csv(file_path, sep=r"\s+")


def add_log_transformations(df):
    """
    Add logarithmic transformations of all variables to the dataframe.

    Parameters:
    -----------
    df : pandas.DataFrame
        The original dataframe

    Returns:
    --------
    pandas.DataFrame
        DataFrame with added log-transformed columns
    """
    df_copy = df.copy()
    df_copy["lvol"] = np.log(df_copy["vol"])
    df_copy["lwht"] = np.log(df_copy["wht"])
    df_copy["lbh"] = np.log(df_copy["bh"])
    df_copy["lpc"] = np.log(df_copy["pc"])
    df_copy["lpsa"] = np.log(df_copy["psa"])
    df_copy["lage"] = np.log(df_copy["age"])

    return df_copy
