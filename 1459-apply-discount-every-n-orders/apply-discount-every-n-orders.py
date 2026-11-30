class Cashier:
    customer = 0

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        Cashier.customer = 0
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        Cashier.customer += 1
        total = 0 

        for i in range(len(product)):
            idx = self.products.index(product[i])
            total += (self.prices[idx] * amount[i]) 

        if Cashier.customer % self.n == 0:
            return total * ((100-self.discount)/100)
        else:
            return total
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)