#There are five trees in Jack's front yard. He checks each tree to find out how tall it is in inches and writes the height on a sheet of paper. 
# Jack's list: 98, 94, 41, 96, and 11. What is the average height of a tree in Jack's front yard?

tree1=98

tree2=94

tree3=41

tree4=96

tree5=11

Total= tree1 + tree2 + tree3 + tree4 + tree5
print(Total)
average=Total/5
print(average)


#Write a program to calculate the number of notes in the given amount?

Amount=int(input("please enter the amount for withdraw :"))

note_1 = Amount//100
note_2=(Amount%100)//50
note_3=((Amount%100)%50)//10

print("notes os 100 rupes" ,note_1)
print("notes os 50 rupes" ,note_2)
print("notes os 10 rupes" ,note_3)


print("marks obtained in 4 subjects :")
math=int(input("math :"))
english=int(input("english :"))
science=int(input("science :"))
hindi=int(input("hindi :"))

sum= math+english+science+hindi

print("sum of,math,engkish,science,hindi")

percentage =(sum/400)*100
print(end="percentage  mark =")
print(percentage)






