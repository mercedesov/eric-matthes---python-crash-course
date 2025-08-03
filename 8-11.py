
def make_great(names):
    new_names = []
    for name in names:
        new_names.append(name + " the Great")
    return new_names

def show_magicians(names):
    for name in names:
        print(name)

magicians = ['Houdini', 'Copperfield', 'Blaine']
great_magicians = make_great(magicians[:])

show_magicians(magicians)
print("---")
show_magicians(great_magicians)
