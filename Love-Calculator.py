name1=input("what's you name: ")
name2=input("what's her name: ")
combine_name=name1+ name2
small_alphabet=combine_name.lower()

t=small_alphabet.count("t")
r=small_alphabet.count("r")
u=small_alphabet.count("u")
e=small_alphabet.count("e")
true=t+r+u+e

l=small_alphabet.count("l")
o=small_alphabet.count("o")
v=small_alphabet.count("v")
e=small_alphabet.count("e")
love=l+o+v+e

love_score=int(str(true)+str(love))
if  love_score<10:
    print("Nai hoga bhai")
elif 10<love_score<=50:
    print(f"Your love score is {love_score} and you are alright together")
elif 50<love_score<100:
    print(f"Your love score is {love_score} and you go together like coke and mentos")
else:
    print(f"you  love score is {love_score}")
