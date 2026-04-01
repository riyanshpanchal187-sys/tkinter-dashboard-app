from tkinter import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class App(Tk):
    def __init__(self):
        super().__init__()
        self.geometry("1200x800")
        self.title("Layout Example")
        self.configure(bg= "#FFFFFF")

    def sidebar(self):
        self.frame= Frame(self,bg= "#ADD8E6",width= 800)
        self.frame.pack(side = LEFT,fill= Y,padx= "30")

        self.label= Label(self.frame,text="💲DASHBOARD",font= ("lucida 19 bold"),bg="#ADD8E6" )
        self.label.pack(pady="20",padx=20)

        self.b1= Button(self.frame, text= "Home",bg="#ADD8E6",anchor= "w",command= self.show_home)
        self.b1.pack(fill= "x",anchor= "nw",padx= "10",pady= "5")

        self.b2= Button(self.frame, text= "information",bg="#ADD8E6",anchor= "w",command= self.show_project)
        self.b2.pack(fill= "x",anchor= "nw",padx= "10",pady= "5")

        self.b3= Button(self.frame, text= "Dashboard",bg="#ADD8E6",anchor= "w")
        self.b3.pack(fill= "x",anchor= "nw",padx= "10",pady= "5")

        self.b4= Button(self.frame, text= "Settings",bg="#ADD8E6",anchor= "w")
        self.b4.pack(fill= "x",anchor= "nw",padx= "10",pady= "5")
        

        self.home= HomePage(self)
        self.project = information(self)
        self.show_home()

    def show_home(self):
        self.project.pack_forget()
        self.home.pack(fill="both", expand=True)

    def show_project(self):
        self.home.pack_forget()
        self.project.pack(fill="both", expand=True)

class HomePage(Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(bg="#FFFFFF")

        Label(self,
              text="Welcome User to Monthly Expense tracking app",
              font=("Times 30 bold"),
              bg="white").pack(pady=20)

        cart_frame = Frame(self, bg="#FFFFFF")
        cart_frame.pack(pady=20)

        self.create_card(cart_frame, "Amount", "$ 1,783")
        self.create_card(cart_frame, "User", "783")
        self.create_card(cart_frame, "profit", "$ 1,783")
        self.create_card(cart_frame, "Orders", "783")

        self.create_graph()


    def create_card(self, parent, title, value):
        card = Frame(parent, bg="#eaeceb", width=300, height=120)
        card.pack(side="left", padx=15)
        card.pack_propagate(False)

        Label(card, text=title, bg="#eaeceb",
              fg="gray", font=("Segoe UI", 15)).pack(anchor="w", padx=10, pady=5)

        Label(card, text=value, bg="#eaeceb",
              fg="green", font=("Segoe UI", 25, "bold")).pack(anchor="w", padx=10)  
        
    def create_graph(self):
        fig, ax = plt.subplots(figsize=(5,3))

        months = ["Jan", "Feb", "Mar", "Apr"]
        expenses = [1200, 1500, 1000, 1800]

        ax.plot(months, expenses, marker='o')
        ax.set_title("Monthly Expenses")

        canvas = FigureCanvasTkAgg(fig, self)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=20)
class information(Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(bg="#FFFFFF")

        Label(self,
              text="🔰Data for Analyse",
              bg="#FFFFFF",
              font="Times 20 bold").pack()

        headers = ["Customer Name", "Country", "Contact", "Order"]

        data = [
            ["David Arthur", "USA", "(877) 876-9098", "72"],
            ["Micheal Cloe", "USA", "(877) 346-9099", "19"],
            ["Adam Khan", "USA", "(877) 665-9100", "38"],
            ["Mohammad Khan", "USA", "(877) 316-9101", "3"],
            ["Krishna Valia", "USA", "(877) 851-9102", "7"],
            ["Jack Morrow", "USA", "(877) 676-9103", "23"],
            ["Abdallah Aamina", "USA", "(877) 756-9104", "21"],
            ["Paul Janet", "USA", "(877) 096-9105", "23"],
        ]

        self.table = Frame(self, bg="white")
        self.table.pack(pady=30)

        # Header row
        for col, text in enumerate(headers):
            label = Label(
                self.table,
                text=text,
                bg="#2e7d32",
                fg="white",
                font=("Arial", 12, "bold"),
                borderwidth=1,
                relief="solid",
                width=20,
                height=2
            )
            label.grid(row=0, column=col)

        # Data rows
        for row, row_data in enumerate(data, start=1):
            for col, value in enumerate(row_data):
                label = Label(
                    self.table,
                    text=value,
                    bg="white",
                    fg="black",
                    borderwidth=1,
                    relief="solid",
                    width=20,
                    height=2
                )
                label.grid(row=row, column=col)


        

if __name__ == "__main__":
    app = App()
    app.sidebar()
    app.mainloop()