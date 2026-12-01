library = []
first_book = input("enter the name of book you own: ")
library.append(first_book)

second_book = input("Enter the another book you own(or press 'Enter' or skip)").strip().lower()
if second_book.lower() == "" :
    print ("your library contain: ",library)
else:
    library.append(second_book )
    print (f"your library contains: {library}")
    
    
you_book = []
your_book = input("Enter the name of book you wish to have in the future: ")
you_book.append(your_book)
your2_book =input("Enter the name of another book you wish to have (or press 'Enter' to skip)").strip().lower()

if your2_book .lower() == "" :
    print (f"your library contain:{you_book}")
else:
    you_book.append(your2_book)
    print (f"your library contains: {you_book}")
    

wish = []
you_wish = input("Enter the name of a book from youro wishlist that you have act requred (or press 'Enter to skip'):")

if your_book.lower() == you_wish  :
    wish.append(you_wish)
    library.append(you_wish)
    print (f"update library:  {library}")
    print ("updated wichlist:","['",your2_book,"']")
elif your2_book.lower() == you_wish:
    wish.append(you_wish)
    library.append(you_wish)
    print (f"update library:  {library}")
    print ("updated wichlist:","['",your_book,"']")
else :
    print (f"update library: {library}")
    print (f"updated wichlist:{you_book}")
    
    
you_denation = input("Enter the name of abbok from your library you wish to donation ate (or press 'Enter' to skip): ").strip()


if  you_denation in library :
     library.remove(you_denation)
     print(f"final library after donations: {library}")
       
else :
     print(f"dont remove any elementd: {library}")
    

