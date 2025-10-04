l = ["uzair", "ali", "uzma", "Umar"]
l_lower = [name.lower() for name in l]
for i in l_lower:
    if(i.startswith("u")):
        print(i)