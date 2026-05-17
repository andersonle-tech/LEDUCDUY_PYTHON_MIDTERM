def is_even(n):
    return n % 2 == 0

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def reverse_string(s):
    return s[::-1]

def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

def sum_digits(n):
    total = 0
    for digit in str(n):
        total += int(digit)
    return total

def main():
    while True:
        print("\n--- MENU ---")
        print("1. Kiem tra so chan/le")
        print("2. Tinh giai thua cua mot so nguyen duong")
        print("3. Dao nguoc chuoi")
        print("4. Dem so nguyen am trong chuoi")
        print("5. Tinh tong cac chu so cua mot so nguyen duong")
        print("0. Thoat chuong trinh")
        
        choice = input("Chon chuc nang (0-5): ")
        
        match choice:
            case '0':
                print("Da thoat chuong trinh.")
                break
            case '1':
                n = int(input("Nhap mot so nguyen: "))
                if is_even(n):
                    print("Số chẵn")
                else:
                    print("Số lẻ")
            case '2':
                n = int(input("Nhap mot so nguyen duong: "))
                if n >= 0:
                    print(f"Giai thua la: {factorial(n)}")
                else:
                    print("Vui long nhap so nguyen duong!")
            case '3':
                s = input("Nhap mot chuoi: ")
                print(f"Chuoi dao nguoc: {reverse_string(s)}")
            case '4':
                s = input("Nhap mot chuoi: ")
                print(f"So luong nguyen am: {count_vowels(s)}")
            case '5':
                n = int(input("Nhap mot so nguyen duong: "))
                if n >= 0:
                    print(f"Tong cac chu so la: {sum_digits(n)}")
                else:
                    print("Vui long nhap so nguyen duong!")
            case _:
                print("Lua chon khong hop le, vui long thu lai.")

if __name__ == "__main__":
    main()