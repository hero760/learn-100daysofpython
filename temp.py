import os
done = True
times = 1
while done:
    if not os.path.exists(str(times)):
        os.makedirs(str(times))
    times += 1
    if times == 46:
        done = False

