start = int(input("please enter starting number "))
end = int(input("please enter ending number"))

squares = []
for i in range(start,end +1):
   squares.append(i*i)
even_squares  =[]
odd_squares  = []

for num in squares:
    if num  % 2 == 0:
      even_squares.append(num)
    else:
       odd_squares.append(num)

print("square values:",squares)
print("even squares values:",even_squares)
print("odd squares value:",odd_squares)
