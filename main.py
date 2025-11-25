#In this variable we define by default the discount code that will be applied later
discount_code= "1234"


import os # Here we import the OS to interact with the operating system and see if the files have been created
import csv # We import the CSV file to handle the comma-separated data

#Here we check if the file exists. If it doesn't exist, it will be created automatically when the code starts.
if not os.path.exists('book.csv'):
    with open('book.csv', 'w', newline='') as libros:
        writer = csv.writer(libros)
        
        writer.writerow(['titulo', 'autor', 'categoria', 'precio', 'cantidad'])
        writer.writerow(['it' , 'robinson', 'terror' , '2000' , '5'])
        writer.writerow(['la mano' , 'robinson', 'suspenso' , '1000' , '5'])
        writer.writerow(['metralleta' , 'robinson', 'accion' , '1000' , '5'])
        writer.writerow(['la cosa' , 'robinson', 'terror' , '10000' , '5'])
        writer.writerow(['el payaso' , 'robinson', 'cfi' , '8000' , '5'])

#Here we also take care of creating the sales file if it hasn't been done yet, to start saving the data
if not os.path.exists('sales.csv'):
    with open('sales.csv', 'w', newline='') as ventas:
        writer= csv.writer(ventas)
        writer.writerow(['comprador' , 'libro' , 'precio' , 'cantidad' , 'precio final'])
        

#The main menu function is responsible for executing each of the functions that control a part of the code. This function is the heart of the code, as it keeps the code running.
def main_menu():
    while True:
        print("\n=======LIBRERIA PANCHITA=======")
        print("\n1. Gestion de inventario")
        print("2. Registro y consultas de vcentas")
        print("3. Estadisticas")
        ask=int(input("Ingrese la opcion que desea realizar(1-3): "))
        
        while True:# This cycle keeps running the options in menu 1; here we can do a whole CRUD for the book inventory 
            if ask == 1:
                print("========================")
                print("\nQue deseas hacer?")
                print("\n1. Registrar producto")
                print("2. Consultar producto")
                print("3. actualizar producto")
                print("4. Eliminar producto")
                print("5. SALIR")

                ask_menu_1=int(input("\ningrese opcion: "))
                # Here we perform validations to determine the user's decision and access that option's menu. We access it through the functions you are calling by name.
                if ask_menu_1 == 1:
                    create_book()
                    continue
                elif ask_menu_1 == 2:
                    search_book()
                elif ask_menu_1 == 3:
                    update_book()
                elif ask_menu_1 == 4:
                    delete_book()
                elif ask_menu_1 == 5:
                    break
                else:
                    print("DATO INVALIDO ingrese un dato nuevamente")
            elif ask == 2:
                regist_sales()
                break
                
            elif ask == 3:
                stats()
                break    #break to stop the code

#This function contains all the logic responsible for creating and storing the data in a .csv file
def create_book():
    while True:
        """Permite ingresar y guardar un nuevo libro."""
        with open('book.csv', 'a', newline='') as libros: # This is the line of code that gives us the input to the .csv code so that the data can be saved successfully by opening it in 'a' so that it is added to the end of the file. `dn dananr` does not discard any of the other saved data.
            writer = csv.writer(libros)

            print("\n--- INGRESA NUEVO LIBRO ---")
            


            title = input("\nNombre: ").strip()
            author= input("Autor: ").strip()
            category = input("categoria: ").strip()
            price = float(input("valor: "))
            quantity=int(input("cantidad: "))
                
         
            
            writer.writerow([title , author , category , price , quantity]) #Here we define the index position where the data entered by the user will be located
            print(f"\nEXITO! Libro {title} creado correctamente")
            break


#In this function we are responsible for reading the files
def search_book():
    with open('book.csv', 'r') as libros:#Here we open the file in R mode, which is only responsible for reading the data inside it
        reader = csv.reader(libros)
        # We loop through and print each row (list of data)
        for book in reader:#This loop prints each of the data items it sees in the row
            print(f"\n| TITULO: {book[0]} | AUTOR: {book[1]} | CATEGORIA: {book[2]} | PRECIO: {book[3]} | CANTIDAD: {book[4]} |")

#The `update` function checks and updates data.
def update_book():
    search_book= input("ingrese el nombre del libro: ")
    
    with open('book.csv', 'r') as libros:#Here we read the file containing the data that we will review to see if it will be edited or not. We open it in read-only mode (R) so as not to modify the data yet.
        data = list(csv.reader(libros))# Here we read the file and convert it into a list so we can copy it again later after entering new information.
        found = False# Here we set a flag to determine whether or not we have found the book we were looking for.   

        for i, fila  in enumerate(data): # In this for loop we take care of reading each of the rows and extracting their index
            if len(fila) > 2 and fila[0] == search_book:#Here we perform a validation to prevent double-row errors when printing the data. Then we compare the data in position 0 to ensure it matches the data entered by the user, allowing the program to proceed to the next code block.
                print("\nLIBRO ENCONTRADO")
                print(f"datos actuales {fila} ")
                
                print("\n Nueva info del libro")
                new_title=input("ingrese el nuevo titulo(ENTER SI NO MODIFICA): ")#These inputs are responsible for receiving new data. If there is no new data and enter is pressed, we proceed to validation.

                if new_title == "": #In this validation we check if the input is empty, then it should keep the name it had from the first time the file was read
                    new_title = fila[0]

                new_author=input("\ningrese el nuevo autor(ENTER SI NO MODIFICA): ")

                if new_author == "":
                    new_author = fila[1]

                new_category=input("\ningrese la nueva categoria(ENTER SI NO MODIFICA): ")
                
                if new_category == "":
                    new_category = fila[2]
                
                new_price=float(input("\ningrese el nuevo precio(ENTER SI NO MODIFICA): "))
                
                if new_price == "":
                    new_price = fila[3]

                new_quantity=int(input("\ningrese la nueva cantidad(ENTER SI NO MODIFICA): "))
                if new_quantity == "":
                    new_quantity = fila[4]

                data[i] = [new_title , new_author , new_category , new_price , new_quantity ]#Here we add the new data after validating it to the data variable
                found = True#We define that if we find what we are looking for, we mark it as true

        if found:# Here we validate that if we find it, then write the previous line of code (data[i]) to the file
            with open('book.csv', 'w', newline='') as libros:#File path to save the information
                writer = csv.writer(libros)
                writer.writerows(data)
            print("\nLIBRO ACTUALIZADO")
        else:#We handle the error where if nothing is found, the code returns an error
            print("\nERROR: Libro no encontrado")

#In this function we are responsible for reading and deleting data that we no longer want in our list
def delete_book():
    search_book=input("ingrese el; nombre del libro: ")
    with open('book.csv', 'r') as libros:
        data = list(csv.reader(libros))#Here we take care of reading all the data within our file
        found = False
        
        for i, fila in enumerate(data):
            if len(fila) > 2 and fila[0] == search_book:# Here we compare that an invisible line is not repeated and that position 0, where the name of our book is located, is the same as the information entered by the user
                found = True
                data.pop(i) # Remove the specific row from the list in memory
                break # Exit the loop
                
        # STEP 2: OVERWRITE IF THERE WERE CHANGES
        if found:
            with open('book.csv', 'w', newline='') as libros:
                writer = csv.writer(libros)
                writer.writerows(data) # We save the 'data' list (which now has one less book)
                print("usuario ENCONTRADO y ELIMINADO")
        else:        
            print(f"Usuario {search_book} no existe. Intente de nuevo ")


#Here we record the book sold and the buyer's name
def regist_sales():
    print("\n----REGISTRO DE VENTAS----")
    while True:#ciclo para que se siga repitiendo
        try:
            ask_menu_2=int(input("1.Registrar Venta \n2.validar stock\n3. SALIR\nque opcion desea realizar?: "))
            if ask_menu_2 == 1:
                discount= input("tiene descuento? (SI/NO): ").lower()#We perform a validation, so that if the user has the discount code we defined from the beginning, one line of code is executed; if they don't have it, the other line is executed, but now the discounted price will not be applied.
                if discount == "no":

                    search_book=input("\ningrese titulo del libro: ")
                    with open('book.csv', 'r') as libros: #We do the same process of going through all our data
                        reader = list(csv.reader(libros))
                        found = False
                        for i,fila in enumerate(reader):
                            if len(fila) > 2 and fila[0] == search_book: #We want the validation to be correct both in the data in the file and in the input provided by the user.
                                print("libro encontrado")
                                buyer=input("\ningrese nombre del comprador: ")#We add the inputs that will be added to the sales file
                                price=float(input("\ningrese precio del libro: "))
                                quantity=int(input("\ningrese la cantidad de libros: "))

                                final_price= (price * quantity)#We'll do a calculation since the person doesn't have the discount code
                                reader[i] = [search_book , buyer , price , quantity  , final_price]#We define the data that we are going to add to our sales file
                                found=True#definimos como verdadero apra despues
                        if found:#If found, the code is executed
                            with open('sales.csv', 'w', newline='') as ventas:#This code is to add the data in case it is true that the book was found and the sales data was saved
                                writer = csv.writer(ventas)
                                writer.writerows(reader)
                            print("\n!EXITO! venta registrada")

                        else:#We executed an error because the book was not found
                            print("\nERROR: libro no encontrado")

                elif discount== "si":#The user enters that they have the discount code


                    discount_validation= input("ingrese el codigo de descuento: ")
                    if discount_validation == discount_code: #Here we verify that the discount code matches the information entered by the user
                        print("CODIGO VALIDO(10%)")

                        search_book=input("\ningrese titulo del libro: ")
                        with open('book.csv', 'r') as libros:
                            reader = list(csv.reader(libros))
                            found = False

                            for i,fila in enumerate(reader):
                                if len(fila) > 2 and fila[0] == search_book:
                                
                                    print("libro encontrado")
                                    buyer=input("\ningrese nombre del comprador: ")
                                    price=float(input("\ningrese precio del libro: "))
                                    quantity=int(input("ingrese la cantidad de libros: "))

                                    final_price= (price * quantity) * 0.90# Here we calculate the price applying the discount
                                    reader[i] = [search_book , buyer , price , quantity , final_price]#We fill in the data that we are going to put later
                                    found=True

                            if found:
                                with open('sales.csv', 'w', newline='') as ventas:# Here we add to the file after validating that the data is true with the found flag
                                    writer = csv.writer(ventas)
                                    writer.writerows(reader)
                                print("\n!EXITO! venta registrada")

                            else:
                                print("\nERROR: libro no encontrado")
                else:
                    print("ERROR: dato invalido solo (SI/NO)")


            elif ask_menu_2 == 2:# In this code we are responsible for checking the current stock of each of the books we have stored
                print("=======STOCK======")
                print("El stock actual de libros es:")
                with open('book.csv', 'r') as stock:# We read and print the data
                    reader= csv.reader(stock)
                    for fila in reader:
                        print(f"|LIBRO: {fila[0]}| STOCK DISPONIBLE: {fila[4]}")
            elif ask_menu_2 == 3:# break for exit
                break
        except ValueError:
            print("ERROR: dato invalido")   # In case of invalid data, it displays an error


def stats():# function that calculates sales statistics
    print("===ventas totales===")
    while True:
        with open('sales.csv', 'r') as stats:
            reader=list(csv.reader(stats))
            for fila in reader:
                print(f"|autor: {fila[1]}| ventas {fila[4]}")#We use the indexes to rank your title and total sales
        break
        
            
            





main_menu()
create_book()
search_book()
update_book() 
delete_book()
regist_sales()
stats()