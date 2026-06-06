products=[]
cart=[]
def add_products():
	n=int(input(" enter no.of produts : "))
	for i in range(n):
		product_name=input("enter product name : ")
		product_price=int(input("enter tha product price : "))
		product_quantity=int(input("enter product quantity : "))
		product={"product_name":product_name,"product_price":product_price,"product_quantity":product_quantity}
		products.append(product)
		print("products added successfully")
add_products()
print("_____________________________________________________________________________")
print("product_name\t\tproduct_price\t\tproduct_quantity")
print("_____________________________________________________________________________")
for i in products:
		print(i["product_name"],"\t\t\t",i["product_price"],"\t\t\t\t",i["product_quantity"])
def search_product():
		product_name=input("enter product name : ")
		for product in products:
			if product["product_name"]==product_name :
				print("product[product_name]==product_name")
				print("product found:",product)
				break			
search_product() 
def add_to_cart():
		product_name=input("enter product name : ")
		product_price=int(input("enter tha product price : "))
		product_quantity=int(input("enter product quantity : "))
		for product in products:
			if product["product_name"]==product_name:
				total=int(product_price) * int(product_quantity)
				product={"product_name":product_name,"product_price":product_price,"product_quantity":product_quantity,"total":total}
				cart.append(product)
				print(total)
				print("product added")
				break
			else:
				print("product not found")
				break
add_to_cart()
def generate_invoices():
		product_quantity=int(input("enter product quantity : "))
		product_price=int(input("enter product price : "))
		product_tax=int(input("enter product tax : "))
		total_amount=int(product_quantity) * int(product_price) + int(product_tax)
		print(total_amount)
generate_invoices()
while True:
	print("\n__________________________E commerce system____________________")
	option=int(input("1.add products\n2.search products\n3.add to cart\n4.generate invoices\n"))
	if option==1:
		print(add_products())
	elif option==2:
		print(search_product())
	elif option==3:
		print(add_to_cart())
	elif option==4:
		print(generate_invoices())
		break
	else:
		print("invalid")
		




		
			
