# Name: __________  Roll No: __________  Unit: 1  Question: 1.1
while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pattern  5.Future option  0.Exit")
    choice = input("Enter choice: ").strip()

    if not choice.isdigit():
        print("Enter a valid number.")
        continue
    choice = int(choice)

    if choice == 0:
        break
    elif choice == 1:
        n = int(input("Enter number: "))
        if n < 2:
            print("Not prime")
        else:
            factors = []
            for i in range(1, n + 1):
                if n % i == 0:
                    factors.append(i)
            prime = len(factors) == 2
            print("Prime factors:", [x for x in factors if x != 1])
            print("Prime" if prime else "Not prime")
    elif choice == 2:
        n = int(input("Enter number: "))
        s = str(n)
        armstrong = sum(int(d) ** len(s) for d in s) == n
        palindrome = s == s[::-1]
        print("Armstrong" if armstrong else "Not Armstrong")
        print("Palindrome" if palindrome else "Not Palindrome")
    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        x, y = abs(a), abs(b)
        while y:
            x, y = y, x % y
        gcd = x
        lcm = 0 if a == 0 or b == 0 else abs(a * b) // gcd
        print("GCD =", gcd, "LCM =", lcm)
    elif choice == 4:
        rows = int(input("Number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    elif choice == 5:
        pass  # Placeholder for a future feature
        print("This option will be added later.")
    else:
        print("Invalid choice.")
        continue
