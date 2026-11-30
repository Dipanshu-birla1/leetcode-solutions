class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n, self.discount, self.count = n, discount, 0
        self.prices = {products[i]: prices[i] for i in range(len(products))}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = sum([self.prices[product[j]] * amount[j] for j in range(len(product))])
        self.count += 1
        if self.count % self.n == 0:
            bill *= ((100 - self.discount) / 100)
        return bill
# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)