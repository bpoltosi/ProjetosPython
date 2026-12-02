from Cliente import Cliente
from Conta import Conta


c1 = Cliente("Bruno", "55996693398")
conta1 = Conta(c1.nome, 1340, 237)

print(
    "Nome titular:", conta1.titular,
    "Numero da Conta:", conta1.numero,
    "Saldo:", conta1.saldo
)

conta1.deposita(100)
conta1.saque(99)
conta1.extrato()
