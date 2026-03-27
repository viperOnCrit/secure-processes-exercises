import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_validate
from sklearn.preprocessing import LabelEncoder


def load_dataset(filepath):
    """
    Item-1: Loading the dataset into a data structure
    """
    df = pd.read_csv(filepath)
    print(f"Dataset loaded successfully with shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    return df


def preprocess_data(df):
    """
    Preprocess the dataset:
    - Remove URL column (not a feature for classification)
    - Handle missing values
    - Encode categorical variables
    """
    # Drop the URL column as per requirements
    df_processed = df.drop('URL', axis=1)
    
    # Handle missing values (replace 'None', 'NA' strings with NaN, then fill)
    df_processed = df_processed.replace(['None', 'NA'], np.nan)
    
    # Separate features and target
    X = df_processed.drop('Type', axis=1)
    y = df_processed['Type']
    
    # Encode categorical variables (check for non-numeric columns)
    label_encoders = {}
    for column in X.columns:
        # Try to convert to numeric, if it fails, it needs encoding
        try:
            pd.to_numeric(X[column], errors='raise')
        except (ValueError, TypeError):
            # This column contains non-numeric data and needs encoding
            le = LabelEncoder()
            # Handle NaN values by converting to string first
            X[column] = X[column].fillna('missing')
            X[column] = X[column].astype(str)
            X[column] = le.fit_transform(X[column])
            label_encoders[column] = le
    
    # Fill remaining NaN values with median for numeric columns
    numeric_cols = X.select_dtypes(include=[np.number]).columns
    X[numeric_cols] = X[numeric_cols].fillna(X[numeric_cols].median())
    
    return X, y, df_processed.columns.tolist()


def train_decision_tree(X, y):
    """
    Item-2: Using the Decision Tree implementation in scikit-learn
    Item-5: Use entropy to determine the quality of a split
    """
    # Create Decision Tree classifier with entropy criterion
    dt_classifier = DecisionTreeClassifier(
        criterion='entropy',  # Item-5: Using entropy for split quality
        random_state=42,
        max_depth=10
    )
    
    print("\nDecision Tree classifier created with entropy criterion")
    return dt_classifier


def evaluate_with_cross_validation(clf, X, y):
    """
    Item-3: Reporting precision and recall for the predicted classes 
    using 10x10-fold cross validation
    """
    print("\nPerforming 10-fold cross validation (repeated 10 times)...")
    
    # Define scoring metrics
    scoring = ['precision_macro', 'recall_macro', 'f1_macro', 'accuracy']
    
    # Perform 10-fold cross validation
    all_precision = []
    all_recall = []
    all_f1 = []
    all_accuracy = []
    
    for i in range(10):
        cv_results = cross_validate(
            clf, X, y, 
            cv=10,  # 10-fold cross validation
            scoring=scoring,
            return_train_score=False
        )
        
        all_precision.extend(cv_results['test_precision_macro'])
        all_recall.extend(cv_results['test_recall_macro'])
        all_f1.extend(cv_results['test_f1_macro'])
        all_accuracy.extend(cv_results['test_accuracy'])
    
    results = {
        'precision': {
            'mean': np.mean(all_precision),
            'std': np.std(all_precision),
            'all_scores': all_precision
        },
        'recall': {
            'mean': np.mean(all_recall),
            'std': np.std(all_recall),
            'all_scores': all_recall
        },
        'f1': {
            'mean': np.mean(all_f1),
            'std': np.std(all_f1),
            'all_scores': all_f1
        },
        'accuracy': {
            'mean': np.mean(all_accuracy),
            'std': np.std(all_accuracy),
            'all_scores': all_accuracy
        }
    }
    
    return results


def get_feature_importance(clf, X, y, feature_names):
    """
    Item-4: Reporting the importance of each feature using the constructed decision tree
    """
    print("\nCalculating feature importance...")
    
    # Train the model on full dataset to get feature importances
    clf.fit(X, y)
    
    # Get feature importances
    importances = clf.feature_importances_
    
    # Create a dataframe for better visualization
    feature_importance_df = pd.DataFrame({
        'Feature': feature_names,
        'Importance': importances
    }).sort_values(by='Importance', ascending=False)
    
    return feature_importance_df


def save_results(cv_results, feature_importance_df):
    """
    Save classification results and feature importance to text files
    """
    # Save classification results
    with open('E11/classification_results.txt', 'w') as f:
        f.write("=" * 70 + "\n")
        f.write("DECISION TREE CLASSIFICATION RESULTS\n")
        f.write("10x10-Fold Cross Validation Results\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"Precision (Macro Average):\n")
        f.write(f"  Mean: {cv_results['precision']['mean']:.4f}\n")
        f.write(f"  Std:  {cv_results['precision']['std']:.4f}\n\n")
        
        f.write(f"Recall (Macro Average):\n")
        f.write(f"  Mean: {cv_results['recall']['mean']:.4f}\n")
        f.write(f"  Std:  {cv_results['recall']['std']:.4f}\n\n")
        
        f.write(f"F1-Score (Macro Average):\n")
        f.write(f"  Mean: {cv_results['f1']['mean']:.4f}\n")
        f.write(f"  Std:  {cv_results['f1']['std']:.4f}\n\n")
        
        f.write(f"Accuracy:\n")
        f.write(f"  Mean: {cv_results['accuracy']['mean']:.4f}\n")
        f.write(f"  Std:  {cv_results['accuracy']['std']:.4f}\n\n")
        
        f.write("=" * 70 + "\n")
        f.write("Individual Fold Results (100 total folds)\n")
        f.write("=" * 70 + "\n\n")
        
        for i in range(len(cv_results['precision']['all_scores'])):
            f.write(f"Fold {i+1:3d}: ")
            f.write(f"Precision={cv_results['precision']['all_scores'][i]:.4f}, ")
            f.write(f"Recall={cv_results['recall']['all_scores'][i]:.4f}, ")
            f.write(f"F1={cv_results['f1']['all_scores'][i]:.4f}, ")
            f.write(f"Accuracy={cv_results['accuracy']['all_scores'][i]:.4f}\n")
    
    print("\nClassification results saved to 'E11/classification_results.txt'")
    
    # Save feature importance
    with open('E11/feature_importance.txt', 'w') as f:
        f.write("=" * 70 + "\n")
        f.write("FEATURE IMPORTANCE ANALYSIS\n")
        f.write("Decision Tree Feature Importance Scores\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"{'Rank':<6} {'Feature':<35} {'Importance Score':<15}\n")
        f.write("-" * 70 + "\n")
        
        for idx, row in feature_importance_df.iterrows():
            f.write(f"{idx+1:<6} {row['Feature']:<35} {row['Importance']:.6f}\n")
        
        f.write("\n" + "=" * 70 + "\n")
        f.write("Note: Higher importance scores indicate more influential features\n")
        f.write("      for the decision tree classification.\n")
    
    print("Feature importance saved to 'E11/feature_importance.txt'")


def main():
    print("Starting Decision Tree Classification Analysis")
    print("=" * 70 + "\n")
    
    # Item-1: Load dataset
    df = load_dataset('E11/DATASET.csv')
    
    # Preprocess data
    X, y, all_columns = preprocess_data(df)
    feature_names = [col for col in all_columns if col != 'Type']
    
    print(f"\nFeatures shape: {X.shape}")
    print(f"Target shape: {y.shape}")
    print(f"Number of features: {len(feature_names)}")
    print(f"Class distribution:\n{y.value_counts()}")
    
    # Item-2 & Item-5: Create Decision Tree with entropy
    dt_classifier = train_decision_tree(X, y)
    
    # Item-3: Evaluate with 10x10-fold cross validation
    cv_results = evaluate_with_cross_validation(dt_classifier, X, y)
    
    print("\n" + "=" * 70)
    print("Cross Validation Results:")
    print("=" * 70)
    print(f"Precision: {cv_results['precision']['mean']:.4f} (+/- {cv_results['precision']['std']:.4f})")
    print(f"Recall:    {cv_results['recall']['mean']:.4f} (+/- {cv_results['recall']['std']:.4f})")
    print(f"F1-Score:  {cv_results['f1']['mean']:.4f} (+/- {cv_results['f1']['std']:.4f})")
    print(f"Accuracy:  {cv_results['accuracy']['mean']:.4f} (+/- {cv_results['accuracy']['std']:.4f})")
    
    # Item-4: Get feature importance
    feature_importance_df = get_feature_importance(dt_classifier, X, y, feature_names)
    
    print("\n" + "=" * 70)
    print("Top 10 Most Important Features:")
    print("=" * 70)
    print(feature_importance_df.head(10).to_string(index=False))
    
    # Save results to files
    save_results(cv_results, feature_importance_df)
    
    print("\n" + "=" * 70)
    print("Analysis Complete!")
    print("=" * 70)


if __name__ == '__main__':
    main()
