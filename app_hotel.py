import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

# --- CAMADA DE MODELO (ORIENTAÇÃO A OBJETOS) ---

class Quarto:
    def __init__(self, tipo, valor_diaria, descricao):
        self.tipo = tipo
        self.valor_diaria = valor_diaria
        self.descricao = descricao

class Hospedagem:
    def __init__(self, quarto, qtd_adultos, qtd_criancas, data_checkin, data_checkout):
        self.quarto = quarto
        self.qtd_adultos = qtd_adultos
        self.qtd_criancas = qtd_criancas
        self.data_checkin = data_checkin
        self.data_checkout = data_checkout

    @property
    def total_dias(self):
        delta = self.data_checkout - self.data_checkin
        return max(delta.days, 1)

    @property
    def valor_total(self):
        # Lógica: Adultos pagam inteira, crianças pagam meia
        base = (self.qtd_adultos * self.quarto.valor_diaria) + (self.qtd_criancas * self.quarto.valor_diaria * 0.5)
        return base * self.total_dias

# --- CAMADA DE INTERFACE (APP) ---

class AppHotel:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Manus Hotel & Resort - Sistema de Reservas")
        self.root.geometry("500x700")
        
        # Estilização
        self.cores = {
            "primaria": "#2C3E50",
            "secundaria": "#E67E22", # Laranja para destaque
            "fundo": "#F5F5F5",
            "texto": "#333333",
            "branco": "#FFFFFF"
        }
        
        self.root.configure(bg=self.cores["fundo"])
        
        # Dados de exemplo (Array de Objetos)
        self.lista_quartos = [
            Quarto("Suíte Standard", 150.0, "Cama de casal, AC, Wi-Fi"),
            Quarto("Suíte Master", 280.0, "Cama King, Hidromassagem, Vista Mar"),
            Quarto("Bangalô Família", 450.0, "2 Quartos, Cozinha, Piscina Privativa")
        ]
        
        self.mostrar_tela_selecao()

    def limpar_tela(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def mostrar_tela_selecao(self):
        self.limpar_tela()
        
        # Header
        header = tk.Frame(self.root, bg=self.cores["primaria"], pady=20)
        header.pack(fill="x")
        tk.Label(header, text="FAÇA SUA RESERVA", font=("Arial", 18, "bold"),
                 bg=self.cores["primaria"], fg=self.cores["branco"]).pack()

        # Formulário
        form = tk.Frame(self.root, bg=self.cores["fundo"], padx=30, pady=20)
        form.pack(fill="both", expand=True)

        # Seleção de Quarto
        tk.Label(form, text="Escolha a Acomodação:", bg=self.cores["fundo"], font=("Arial", 10, "bold")).pack(anchor="w")
        self.combo_quarto = ttk.Combobox(form, values=[q.tipo for q in self.lista_quartos], state="readonly")
        self.combo_quarto.current(0)
        self.combo_quarto.pack(fill="x", pady=(0, 15))

        # Quantidade de Pessoas
        tk.Label(form, text="Quantidade de Adultos:", bg=self.cores["fundo"]).pack(anchor="w")
        self.entry_adultos = tk.Spinbox(form, from_=1, to=10)
        self.entry_adultos.pack(fill="x", pady=(0, 15))

        tk.Label(form, text="Quantidade de Crianças:", bg=self.cores["fundo"]).pack(anchor="w")
        self.entry_criancas = tk.Spinbox(form, from_=0, to=10)
        self.entry_criancas.pack(fill="x", pady=(0, 15))

        # Datas (Simulação de DatePicker)
        tk.Label(form, text="Data de Check-in (DD/MM/AAAA):", bg=self.cores["fundo"]).pack(anchor="w")
        self.entry_checkin = tk.Entry(form)
        self.entry_checkin.insert(0, datetime.now().strftime("%d/%m/%Y"))
        self.entry_checkin.pack(fill="x", pady=(0, 15))

        tk.Label(form, text="Data de Check-out (DD/MM/AAAA):", bg=self.cores["fundo"]).pack(anchor="w")
        self.entry_checkout = tk.Entry(form)
        self.entry_checkout.pack(fill="x", pady=(0, 15))

        # Botão Calcular
        tk.Button(form, text="CALCULAR RESERVA", bg=self.cores["secundaria"], fg="white",
                  font=("Arial", 12, "bold"), pady=10, command=self.processar_reserva).pack(fill="x", pady=20)

    def processar_reserva(self):
        try:
            # Validações
            idx = self.combo_quarto.current()
            quarto_selecionado = self.lista_quartos[idx]
            
            adultos = int(self.entry_adultos.get())
            criancas = int(self.entry_criancas.get())
            
            d_in = datetime.strptime(self.entry_checkin.get(), "%d/%m/%Y")
            d_out = datetime.strptime(self.entry_checkout.get(), "%d/%m/%Y")
            
            if d_out <= d_in:
                raise ValueError("A data de saída deve ser após a data de entrada.")

            # Instanciando o objeto Hospedagem (POO)
            reserva = Hospedagem(quarto_selecionado, adultos, criancas, d_in, d_out)
            self.mostrar_resumo(reserva)

        except Exception as e:
            messagebox.showerror("Erro na Reserva", f"Verifique os dados: {str(e)}")

    def mostrar_resumo(self, reserva):
        self.limpar_tela()
        
        header = tk.Frame(self.root, bg=self.cores["secundaria"], pady=20)
        header.pack(fill="x")
        tk.Label(header, text="RESUMO DA ESTADIA", font=("Arial", 18, "bold"),
                 bg=self.cores["secundaria"], fg="white").pack()

        info = tk.Frame(self.root, bg=self.cores["branco"], padx=30, pady=30, relief="groove", borderwidth=1)
        info.pack(pady=30, padx=20, fill="both")

        detalhes = [
            ("Acomodação:", reserva.quarto.tipo),
            ("Período:", f"{reserva.total_dias} noites"),
            ("Hóspedes:", f"{reserva.qtd_adultos} Adultos, {reserva.qtd_criancas} Crianças"),
            ("Check-in:", reserva.data_checkin.strftime("%d/%m/%Y")),
            ("Check-out:", reserva.data_checkout.strftime("%d/%m/%Y")),
            ("-" * 20, "-" * 20),
            ("VALOR TOTAL:", f"R$ {reserva.valor_total:.2f}")
        ]

        for label, valor in detalhes:
            f = tk.Frame(info, bg=self.cores["branco"])
            f.pack(fill="x", pady=5)
            tk.Label(f, text=label, font=("Arial", 10, "bold"), bg=self.cores["branco"]).pack(side="left")
            tk.Label(f, text=valor, font=("Arial", 10), bg=self.cores["branco"]).pack(side="right")

        tk.Button(self.root, text="NOVA RESERVA", bg=self.cores["primaria"], fg="white",
                  command=self.mostrar_tela_selecao).pack(pady=20)

    def rodar(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AppHotel()
    app.rodar()
