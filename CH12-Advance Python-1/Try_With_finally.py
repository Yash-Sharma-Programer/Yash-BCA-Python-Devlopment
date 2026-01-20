def main():
    try :
        a = int(input("Hey, Enter a number: "))
        print(a)
        return
    except ValueError as v:
        print(v)
        return

    finally:
        print("Hey, I am inside a finally block")



main()