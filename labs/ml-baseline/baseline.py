"""Compare a constant-price baseline with linear regression."""

import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


def main() -> None:
    housing = fetch_california_housing()
    features_train, features_test, targets_train, targets_test = train_test_split(
        housing.data,
        housing.target,
        test_size=0.2,
        random_state=42,
    )

    baseline_value = float(np.median(targets_train))
    baseline_predictions = np.full(targets_test.shape, baseline_value)
    baseline_mae = mean_absolute_error(targets_test, baseline_predictions)

    model = LinearRegression()
    model.fit(features_train, targets_train)
    model_predictions = model.predict(features_test)
    model_mae = mean_absolute_error(targets_test, model_predictions)

    income_index = housing.feature_names.index("MedInc")
    income_threshold = float(np.median(features_train[:, income_index]))
    lower_income = features_test[:, income_index] < income_threshold
    higher_income = ~lower_income

    print(f"Dataset shape: {housing.data.shape}")
    print(f"Training rows: {len(features_train)}")
    print(f"Test rows: {len(features_test)}")
    print(f"Baseline median: {baseline_value:.3f} ($100,000 units)")
    print(f"Baseline test MAE: {baseline_mae:.3f} ($100,000 units)")
    print(f"Linear regression test MAE: {model_mae:.3f} ($100,000 units)")
    print(f"MAE improvement: {baseline_mae - model_mae:.3f} ($100,000 units)")
    print(f"Training median MedInc: {income_threshold:.3f}")
    for label, group in (("Below median MedInc", lower_income),
                         ("At or above median MedInc", higher_income)):
        group_mae = mean_absolute_error(targets_test[group], model_predictions[group])
        print(f"{label}: {group.sum()} rows, MAE {group_mae:.3f} ($100,000 units)")


if __name__ == "__main__":
    main()
