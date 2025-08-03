
def make_great(names):
    for i in range(len(names)):
        names[i] = names[i] + " the Great"

def show_magicians(names):
    for name in names:
        print(name)

magicians = ['Houdini', 'Copperfield', 'Blaine']
make_great(magicians)
show_magicians(magicians)
