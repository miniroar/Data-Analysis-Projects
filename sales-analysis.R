library(ggplot2)
library(dplyr)


sales_data <- data.frame(
  Product = c('Laptop', 'Phone', 'Tablet', 'Monitor', 'Headphones'),
  Sales = c(50000, 35000, 20000, 25000, 15000),
  Profit = c(12000, 8000, 5000, 6000, 3000)
)

print(sales_data)

summary(sales_data)


plot <- ggplot(sales_data, aes(x = Product, y = Sales, fill = Product)) +
  geom_bar(stat = 'identity') +
  ggtitle('Sales Analysis') +
  xlab('Products') +
  ylab('Sales')

print(plot)


high_profit <- sales_data %>%
  filter(Profit > 5000)

print(high_profit)