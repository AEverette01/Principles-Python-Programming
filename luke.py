relations = {'Darth Vader':'father', 'Leia':'sister', 'Han':'brother in law', 'R2D2':'droid', 'Rey':'Padawan', 'Tatooine':'homeworld'}

def relation(key):
    if (key == 'Darth Vader'):
        print("No, I am your father")

    else:
        print("Luke, I am your {}".format(relations[key]))

key = input("Which character do you want to relate to Luke? ")

relation(key)
