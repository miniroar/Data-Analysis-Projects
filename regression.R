# Linear regression: what explains diamond prices?
d <- read.csv("diamonds.csv")
d <- subset(d, x > 0 & y > 0 & z > 0)

set.seed(42)
idx <- sample(nrow(d), floor(0.8 * nrow(d)))
train <- d[idx, ]
test <- d[-idx, ]

model <- lm(log(price) ~ log(carat) + cut + color + clarity, data = train)
print(summary(model))

# Test-set performance
pred <- predict(model, test)
r2 <- 1 - sum((log(test$price) - pred)^2) / sum((log(test$price) - mean(log(test$price)))^2)
mape <- mean(abs(exp(pred) - test$price) / test$price) * 100
cat("Rows:", nrow(d), " Test R2 (log price):", round(r2, 3), " Mean absolute % error:", round(mape, 1), "\n")

png("residuals.png", width = 900, height = 600)
plot(pred, log(test$price) - pred, pch = ".", xlab = "Predicted log price", ylab = "Residual")
abline(h = 0, col = "red")
invisible(dev.off())
