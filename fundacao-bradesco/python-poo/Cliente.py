
class Cliente:
    def __init__(self, nome, telefone):
        self._nome = nome
        self._telefone = telefone

    # Getter e setter do nome
    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, nome):
        self._nome = nome

    # Getter e setter do telefone
    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, telefone):
        self._telefone = telefone
