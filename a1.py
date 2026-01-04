def Linear_search(arr, targets):
    steps = 0
    for i in range(len(arr)):
        steps += 1
        if arr[i] == targets:
            print("found after", steps, "steps")
            return
    print("not found after", steps, "steps")


arr = [ 10,20,30,40,50]

Linear_search(arr,10)
Linear_search(arr,50)
Linear_search(arr,99)