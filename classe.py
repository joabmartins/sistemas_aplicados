# classe é a receita do objeto
class Cachorro:
    # atributo da classe - todos terão o mesmo
    especie = "Canis familiaris"
    # construtor
    def __init__(self, nome, raca, idade):
        # atributo de instância -  cada um terá o seu
        self.nome = nome
        self.raca = raca
        self.idade = idade
        print(f"Novo cachorro criado: {self.nome}")

    # comportamento
    def latir(self):
        print("Au au!")

class Gato:
    especie = "Felis catus"

    def __init__(self, nome, cor_pelo, peso):
        self.nome = nome
        self.cor_pelo = cor_pelo
        self.peso = peso
        print(f"Novo gato criado: {nome}")
    
    def miar(self):
        print("miau!")

    def cacar(self, presa):
        if self.peso > presa.peso:
            print("caçou a presa com sucesso!")
        else:
            presa.escapar()
            
class Presa:
    def __init__(self, peso, defesa):
        self.peso = peso
        self.defesa = defesa

    def escapar(self):
        print("A presa escapou!")

# método principal - primeira função a ser chamada
if __name__ == "__main__":
    # instanciar objetos
    rex = Cachorro("Rex", "Pastor Alemão", 5)
    lassie = Cachorro("Lassie", "Rough Collie", 2.5)
    # interagir com o objeto
    rex.latir()
    lassie.latir()
    # instaciar objetos gatos
    garfield = Gato("Garfield", "laranja", 6)
    frajola = Gato("Frajola", "rajado", 3.5)
    # interajir com o objeto gato
    garfield.miar()
    frajola.miar()
    # instanciar a presa
    coelho = Presa(4, "correr")
    # caçar a presa
    garfield.cacar(coelho)
    frajola.cacar(coelho)
