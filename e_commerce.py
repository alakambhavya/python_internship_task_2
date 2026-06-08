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
	print("_____________________________________________________________________________")
	print("product_name\t\tproduct_price\t\tproduct_quantity")
	print("_____________________________________________________________________________")
	for i in products:
		print(i["product_name"],"\t\t\t",i["product_price"],"\t\t\t\t",i["product_quantity"])
	print("product added successfully")
def search_product():
		if products:
			product_name=input("enter product name : ")   
			temp=[]
			for i in products:
				temp.append(i['product_name'])                                                                                                                                                                                   
				if  product_name in temp:
					print("product found:")
				else:  
					print("product not found")
		else:
			print("product is not there")			
def add_to_cart():
		
		if products:
			product_name=input("enter product name : ")
			product_price=int(input("enter tha product price : "))
			product_quantity=int(input("enter product quantity : "))
			for i in products:
				if i["product_name"]==product_name:
					total=int(product_price) * int(product_quantity)
					details={"product_name":product_name,"product_price":product_price,"product_quantity":product_quantity,"total":total}
					cart.append(details)
					print(total)
					print("product added")
					print(cart)
				else:	
					print("product not added")
		else:
			print("product is not there")
		
def generate_invoices():
		if products:
			product_quantity=int(input("enter product quantity : "))
			product_price=int(input("enter product price : "))
			product_tax=int(input("enter product tax : "))
			total_amount=int(product_quantity) * int(product_price) + int(product_tax)
			print(total_amount)
		else:
			print("product is not there")
def menu():
	while True:
		print("\n__________________________E commerce system____________________")
		option=int(input("1.add_products\n2.search_products\n3.add_to_cart\n4.generate_invoices\n"))
		if option==1:
			add_products()		
		elif option==2:
			search_product()
		elif option==3:
			add_to_cart()
		elif option==4:
			generate_invoices()
		else:
			print("invalid option")
			break
menu()


		
			
