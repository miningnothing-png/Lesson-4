Amount = int(input("Enter the ammount to be withdrawn: "))
note1 = Amount//100
note2 = (Amount%100)//50
note3 = ((Amount%100)%50)//10
note4 = (((Amount%100)%50)%10)//5
print("Amount of 100 dollar bills is: ", note1)
print("Amount of 50 dollar bills is: ", note2)
print("Amount of 10 dollar bills is: ", note3)
print("Amount of 5 dollar bills is: ", note4)