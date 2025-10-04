for i in range(0,100):
    if(i == 50):
        break

    print(i)

# for continue

for i in range(0, 50):
    if i in range( 10, 20):
        continue
    print(i)

# for steps in continue

for i in range(0, 50):
    if i in range( 10, 20, 2):
        continue
    print(i)