# E-Commerce-Customer-Analytics-Using-Data-Analytics
Analyzes an e-commerce dataset of ~25,000 transactions from 8,442 customers using Python . Covers revenue evaluation (₹10.1M), customer segmentation (VIP to Low-Value), conversion &amp; cart abandonment (42%), marketing channel &amp; product category performance, payment preferences, and customer ratings (3.95/5) to drive data-driven decisions.

I used Python, pandas, and Matplotlib to analyze 25,000 e-commerce sessions from 8,442 customers. I wanted to answer two questions: where did revenue come from, and how often did shoppers leave a cart without buying? This repository contains my analysis notebooks, charts, and project report.

Results at a glance
Metric	Result
Total recorded revenue	₹10,116,169
Unique customers	8,442
Total sessions	25,000
Sessions with a purchase	5,616
Sessions marked as cart abandoned	10,501
What I found
Cart abandonment was recorded in 42% of all sessions. I calculated this as 10,501 abandoned-cart sessions divided by 25,000 total sessions. This is not the percentage of started carts that were abandoned. The result makes checkout worth investigating, but it does not explain why shoppers left.
Product Category 2 led sales, with ₹2,037,576 in recorded revenue. The ranking is based on revenue, not profit.
Marketing Channel 5 brought in the most recorded revenue. Before recommending a budget increase, I would compare that revenue with the cost of acquiring customers through each channel.
Customer value varied across segments. Many customers fell into the Low Value segment, while VIP and Loyal customers were important revenue contributors. A useful follow-up would be to track which customers move between these groups over time.
I’ve kept the dataset’s numeric labels for categories and channels rather than assigning them unverified names.

Explore the project
Folder	What you’ll find
notebooks/	The Python analysis behind the metrics, segment comparisons, and visualizations
report/	The full project report, including the methodology and interpretation of results
screenshots/	Selected charts from the analysis
data/	Project data or instructions for obtaining it
For a quick overview, start with the charts in screenshots/. To see how the figures were calculated, open the analysis in notebooks/.

Data source
Kundan Sagar Bedmutha, Indian E-Commerce Customer Behavior & Purchase Dataset, published on Kaggle:

https://www.kaggle.com/datasets/kundanbedmutha/indian-e-commerce-customer-behavior-and-purchase
