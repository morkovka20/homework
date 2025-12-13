# You are being given array of stock prices in a day.
# Calculate maximum profit you could have gotten in that day.

prices = [12, 2, 5, 1, 9, 15]

min_price = prices[0]
max_price = 0
mx_profit = 0
profit = None
for i in prices: # loop is O(n)
    if i < min_price:
        min_price = i
    profit = i - min_price
    if profit > mx_profit:
        mx_profit = profit
print(mx_profit)

# O(n)