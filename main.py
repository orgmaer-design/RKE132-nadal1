#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi.

#algus
#küsi kasutajalt eesnime
#salvesta väärtus muutujasse first_name
#küsi kasutajalt perekonnanime
#salvesta väärtus muutujasse last_name
#väljastab tervituse "Hello, <eesnimi + prekonnanimi>!"
#lõpp

first_name = input("enter your first name:")
#print("Hello," + first_name + "!")
last_name = input("enter your last name:")
#f-string
print(f"Hello, {first_name} {last_name}!")

