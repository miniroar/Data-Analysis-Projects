# Diamond Price Linear Regression (R)
Data: diamonds dataset (ggplot2), 53,920 rows after removing zero dimensions.
Model: log(price) ~ log(carat) + cut + color + clarity, 80/20 train-test split.
Run: `Rscript regression.R`
Result: test R-squared 0.983 on log price; mean absolute error about 10.4% of price. See residuals.png.
