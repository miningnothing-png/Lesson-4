print("Enter makrs obtained in 5 subjects: ")
math = int(input("maths: "))
music = int(input("music: "))
geology = int(input("geology: "))
english = int(input("english: "))
science = int(input("science: "))
sum = math+music+english+geology+science
avg = (sum/500)*100
print("The sum of maths, music, geology, english and science are: ", sum)
print("The average of all the subjects is: ", avg)