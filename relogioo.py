import tkinter as tk
from datetime import date, datetime, time 



class Janela():
 def __init__(self): 
    self.janela = tk.Tk() 
    
    
 def CriarJanela(self): 
    self.janela.title("RELOGIO")
    self.janela.geometry("500x500") 
    self.janela["bg"] = "#1B004B" 
    self.icone = tk.PhotoImage(file ="relogioicon.png") 
    self.janela.iconphoto(True, self.icone) 
    
    self.escolha() 
    self.texto() 
    
    self.janela.mainloop() 
    
 def conversao(self): 
  self.dataagora = datetime.now() 
  self.dia = self.dataagora.strftime("%A") 
  self.mes = self.dataagora.strftime("%B") 
  self.H = self.dataagora.hour 
  self.name = "Iris Costa" 
  self.Hora_agora = self.dataagora.strftime("%H:%M:%S")
  
  
 def texto(self):
    self.conversao() 
    
    self.data = tk.Label(self.janela, font = ("Times New Roman", 16), fg = "white", bg = "#1B004B") 
    self.data.pack(pady = 2)
    self.horas = tk.Label(self.janela, font = ("Times New Roman", 30), fg = "white", bg = "#1B004B") 
    self.horas.pack(pady = 2) 
    self.atualizar()
    
    
 def escolha(self): 
    self.conversao() 
    
    if 6 <= self.H < 12: 
     self.imagem_dia()
     self.bomdia = tk.Label (self.janela, text = f"Bom dia {self.name}!", font = ("Times New Roman", 13), fg = "white", bg = "#1B004B") 
     self.bomdia.pack(pady = 20)
    
    elif 12 < self.H < 18: 
     self.imagem_dia()
     self.boatarde = tk.Label (self.janela, text = f"Bom tarde {self.name}!", font = ("Times New Roman", 13), fg = "white", bg = "#1B004B") 
     self.boatarde.pack(pady = 3) 
        
    elif 5 < self.H >= 19: 
     self.imagem_noite() 
     self.boanoite = tk.Label (self.janela, text = f"Bom noite {self.name}!", font = ("Times New Roman", 13), fg = "white", bg = "#1B004B") 
     self.boanoite.pack(pady = 20) 
     
 def imagem_noite(self): 
  self.lua = tk.PhotoImage(file="luaicon.png") 
  self.lua = self.lua.subsample(11, 11) 
  self.label_imagem = tk.Label(self.janela, image=self.lua, bg ="#1B004B") 
  self.label_imagem.pack()
 
 def imagem_dia(self):
  self.sol = tk.PhotoImage(file = "solicon.png")
  self.sol = self.sol.subsample(11, 11)
  self.label_imagem2 = tk.Label(self.janela, image= self.sol, bg = "#1B004B")
  self.label_imagem2.pack(pady = (100, 10))

 def atualizar(self):
     self.conversao()
     self.horas.config(text = self.Hora_agora)
     self.data.config(text=f"{self.dia}, {self.dataagora.day} do {self.mes} de {self.dataagora.year}")
     self.janela.after(1000, self.atualizar)




janela_ = Janela() 
janela_.CriarJanela()