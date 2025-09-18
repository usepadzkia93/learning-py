# A simple command-line calculator program in Python

def add(x, y):
    """Adds two numbers"""
    return x + y

def subtract(x, y):
    """Subtracts two numbers"""
    return x - y

def multiply(x, y):
    """Multiplies two numbers"""
    return x * y

def divide(x, y):
    """Divides two numbers"""
    # Check for division by zero
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

def calculator():
    """Main function to run the calculator"""
    print("Selamat datang di Kalkulator CLI sederhana!")
    print("Pilih operasi:")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")

    while True:
        # Get user's choice
        choice = input("Masukkan pilihan (1/2/3/4): ")

        # Validate choice
        if choice in ['1', '2', '3', '4']:
            try:
                # Get user's numbers
                num1 = float(input("Masukkan angka pertama: "))
                num2 = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Input tidak valid. Mohon masukkan angka.")
                continue

            # Perform the calculation based on choice
            if choice == '1':
                print(f"Hasil: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Hasil: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Hasil: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"Hasil: {num1} / {num2} = {result}")

            # Ask user if they want to perform another calculation
            next_calculation = input("Apakah Anda ingin melakukan perhitungan lain? (ya/tidak): ")
            if next_calculation.lower() != 'ya':
                print("Terima kasih telah menggunakan kalkulator!")
                break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

# Run the calculator
if __name__ == "__main__":
    calculator()