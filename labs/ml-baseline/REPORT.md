# California housing baseline and linear regression

## Task and data

Predict the median house value for a California census block group from eight
numeric features. The target is measured in units of $100,000. These records
describe areas, not sale prices for individual homes. The dataset contains
20,640 rows.

## Method and results

The script uses an 80/20 random train/test split with `random_state=42`:
16,512 training rows and 4,128 test rows. The constant baseline predicts the
median target value from the training set for every test row. Linear regression
is fitted on the training features and targets. Both methods are evaluated on
the same held-out test rows with mean absolute error (MAE).

| Method | Test MAE, $100,000 units |
| --- | ---: |
| Training-median baseline | 0.874 |
| Linear regression | 0.533 |

The model's MAE is lower by 0.341 units (about $34,100). MAE averages the
absolute distance between a prediction and the observed target. It fits this
exercise because the goal is to estimate a numeric value and the result is
easy to interpret in the target's units: model MAE 0.533 corresponds to about
$53,300. It is an average error, not a guarantee for any individual area.

For a diagnostic slice, the `MedInc` threshold of 3.546 is calculated from
training features only. On test rows, the model's MAE is 0.464 for the 2,116
rows below that threshold and 0.606 for the 2,012 rows at or above it. The
larger mean error in the higher-income group is a concrete failure pattern to
investigate before considering any use of this model.

## Limits and reproduction

The training-set median and `MedInc` threshold are calculated without using
test targets. The model is fitted only on training rows. This keeps test data
out of the fitting and threshold choice.

The random split may place related geographic areas in both sets, so this
result does not establish performance on a new region or at a later date.
The dataset is historical area-level data and should not be used as a current
price estimate for an individual home. These comparisons do not prove that
every prediction in one income group is better or worse than every prediction
in the other. We did not examine other subgroups or individual large errors.

The source is scikit-learn's [California housing dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html).
The project dependency versions are recorded in the repository's `uv.lock`;
the dataset download is cached locally and is not committed to the repository.
From the repository root, with Python 3.13 and uv installed, run:

```bash
uv run --locked --package ml-baseline python labs/ml-baseline/baseline.py
```

The first dataset load requires internet access. Expected output includes
20,640 rows, the 16,512/4,128 split, test MAEs near 0.874 and 0.533, and
the two `MedInc` group MAEs near 0.464 and 0.606. The fixed random seed makes
the split repeatable for the same dataset and dependency versions.
