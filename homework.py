start=int(input("enter the start of the range:"))
end=int(input("enter the end of the range:"))

squares=[num**2 for num in range(start,end+1)]

even_squares=[sq for sq in squares if sq%2==0]
odd_squares=[sq for sq in squares if sq%2!=0]

print("all the squares values:",squares)
print("all the even square values",even_squares)
print("all the odd square values",odd_squares)