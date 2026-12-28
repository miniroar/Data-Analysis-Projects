# Wholesale Customer Segmentation (K-means)
Data: UCI Wholesale Customers dataset, 440 customers (CC BY 4.0).
Method: log transform, standardisation, K-means for k=2 to 7, silhouette score, PCA plot.
Run: `pip install pandas numpy matplotlib seaborn scikit-learn` then `python cluster.py`
Result: k=2 scored best (silhouette 0.29, so the separation is modest). One segment buys more milk, grocery and detergents; the other buys more fresh and frozen goods.
