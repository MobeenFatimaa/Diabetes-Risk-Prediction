"""
Missing Values Handler Module

Author: Mobeen Fatima
Description: Provides logic for introducing realistic, controlled missing data (NaNs)
             into dataframes or record dictionaries for data quality testing.
"""

import random
from typing import Dict, Any, List, Optional
import numpy as np
import pandas as pd


def inject_missing_value(val: Any, missing_prob: float = 0.02) -> Any:
    """
    Randomly replaces a single scalar value with np.nan based on a probability threshold.
    
    Args:
        val: The original value.
        missing_prob: Probability (between 0.0 and 1.0) of converting value to np.nan.
        
    Returns:
        Original value or np.nan.
    """
    if random.random() < missing_prob:
        return np.nan
    return val


def add_missing_values(
    df: pd.DataFrame, 
    missing_rate: float = 0.02,
    target_columns: Optional[List[str]] = None
) -> pd.DataFrame:
    """
    Injects missing values (NaN) across specified columns in a Pandas DataFrame.
    
    Args:
        df: Input DataFrame.
        missing_rate: Proportion of values to randomly replace with NaN per target column.
        target_columns: List of column names to apply missingness to. 
                        If None, applies to all numeric and biometric features.
                        
    Returns:
        DataFrame with simulated missing values.
    """
    df = df.copy()
    
    if target_columns is None:
        # Default target columns where missing lab values or measurements commonly occur
        target_columns = [
            "Height_cm", "Weight_kg", "Blood_Glucose", "HbA1c", 
            "Fasting_Blood_Sugar", "Exercise_Hours_Per_Week", 
            "Daily_Walking_Minutes", "Sleep_Hours", "Total_Cholesterol"
        ]
    
    for col in target_columns:
        if col in df.columns:
            # Create a mask for values to set as NaN
            mask = np.random.rand(len(df)) < missing_rate
            df.loc[mask, col] = np.nan
            
    return df