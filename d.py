num=int(input("enter a number:"))
oddnumbers=[i for i in range(2,num)if i%2!=0]
print("odd numbers")
fruit=["apple","bannana","mango","kiwi"]
update=[fruit.capitalize()for fruit in fruit]
print("updated list",update)