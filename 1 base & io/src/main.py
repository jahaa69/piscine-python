def fizzbuzz():
    
    xrange=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
    for x in  xrange: 
        fizz = not x % 3 
        buzz= not x % 5
        if fizz:
            print("fizz",x)
        elif buzz:
            print("buzz",x)
        elif fizz and buzz:
            print("fizzbuzz",x)

    print("fini")

fizzbuzz()