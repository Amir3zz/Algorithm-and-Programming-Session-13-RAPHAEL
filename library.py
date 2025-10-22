class libraryMembership:
    def __init__(self, name, memberID, borrowedBooks):
        self.name = name
        self.memberID = memberID
        self.__borrowedBooks = borrowedBooks
    
    def borrowBook (self, bookName):
        self.__borrowedBooks.append(bookName)

    def returnBook (self, bookName):
        if bookName in self.__borrowedBooks:
            self.__borrowedBooks.remove(bookName)
            print(bookName, "has been removed")
        else:
            print(bookName, "does not exist")
    
    def getName (self):
        print(self.name)
    
    def setName (self, newName):
        if newName is None:
            return False
        newName = newName.strip() #strip gets rid of spaces so " " still counts as blank
        if newName:
            self.name = newName
        else:
            print("Name cannot be blank... idiot.")
    
    def showInfo(self):
        print(f"{self.name} (ID: {self.memberID}) — Borrowed: {self.__borrowedBooks}")

B1 = libraryMembership("John", 2902, ["LOL", "GHG"])
B1.showInfo()
B1.borrowBook("Jungle")
B1.showInfo()

B1.returnBook("Jungle")
B1.returnBook("KJK")
B1.showInfo()

B1.setName(" ")
B1.getName()