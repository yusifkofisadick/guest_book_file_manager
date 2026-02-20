from pathlib import Path as p

path = p('guest-book.txt')
prompt = "Hello, Enter your name and 'q' to end "

names_list = []

while True:
    name = input(prompt)
    if name == 'q':
        break

    names_list.append(name)

names = ''

for name in names_list:
   names += f"{name}\n"


path.write_text(names)
