import csv
import random
from datetime import date, timedelta

# Listas de dados fictícios brasileiros
primeiros_nomes_m = [
    "João", "Pedro", "Carlos", "Marcos", "Lucas", "Rafael", "Bruno", "Felipe", "André", "Gustavo",
    "Rodrigo", "Thiago", "Diego", "Mateus", "Gabriel", "Henrique", "Eduardo", "Leonardo", "Alexandre", "Fernando",
    "Paulo", "Ricardo", "Sérgio", "Marcelo", "Renato", "Fábio", "Leandro", "Vinícius", "Caio", "Murilo",
    "Otávio", "Davi", "Samuel", "Enzo", "Guilherme", "Augusto", "Danilo", "Márcio", "Cláudio", "Antônio"
]

primeiros_nomes_f = [
    "Maria", "Ana", "Juliana", "Fernanda", "Camila", "Patrícia", "Aline", "Beatriz", "Larissa", "Vanessa",
    "Mariana", "Gabriela", "Amanda", "Letícia", "Priscila", "Renata", "Cristina", "Luciana", "Tatiana", "Débora",
    "Carla", "Sandra", "Mônica", "Adriana", "Simone", "Cláudia", "Elaine", "Viviane", "Natália", "Isabela",
    "Bruna", "Luana", "Jéssica", "Rafaela", "Lívia", "Eduarda", "Vitória", "Sophia", "Alice", "Laura"
]

sobrenomes = [
    "Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves", "Pereira", "Lima", "Gomes",
    "Costa", "Ribeiro", "Martins", "Carvalho", "Almeida", "Lopes", "Sousa", "Fernandes", "Vieira", "Barbosa",
    "Rocha", "Dias", "Nascimento", "Andrade", "Moreira", "Nunes", "Marques", "Machado", "Mendes", "Freitas",
    "Cardoso", "Ramos", "Gonçalves", "Araújo", "Melo", "Cavalcanti", "Monteiro", "Moura", "Correia", "Teixeira",
    "Pinto", "Azevedo", "Cunha", "Barros", "Pires", "Fonseca", "Miranda", "Campos", "Borges", "Medeiros"
]

coordenadores = [
    "Ana Paula Mendes", "Carlos Eduardo Lima", "Fernanda Costa", "Roberto Alves", "Juliana Ferreira",
    "Marcos Vinícius Santos", "Patrícia Oliveira", "Ricardo Souza", "Camila Rodrigues", "Thiago Pereira",
    "Luciana Gomes", "Felipe Martins", "Adriana Carvalho", "Gustavo Almeida", "Renata Lopes",
    "Diego Ribeiro", "Simone Vieira", "André Barbosa", "Cristina Rocha", "Leonardo Dias"
]

logradouros = ["Rua", "Avenida", "Travessa", "Alameda", "Praça", "Estrada", "Rodovia", "Beco", "Largo", "Via"]

nomes_ruas = [
    "das Flores", "dos Pinheiros", "Brasil", "São Paulo", "Rio de Janeiro", "das Acácias", "do Comércio",
    "da Liberdade", "das Palmeiras", "Central", "das Rosas", "do Sol", "da Paz", "das Orquídeas",
    "Presidente Vargas", "Tiradentes", "Sete de Setembro", "Independência", "da República", "das Américas",
    "dos Ipês", "das Mangueiras", "do Bosque", "das Violetas", "da Saudade", "Nova", "Velha", "Principal",
    "das Pedras", "do Rio", "das Estrelas", "da Lua", "do Campo", "das Árvores", "dos Girassóis"
]

bairros = [
    "Centro", "Jardim América", "Vila Nova", "Bela Vista", "Santa Cruz", "São José", "Boa Vista",
    "Jardim Europa", "Vila Maria", "Parque Industrial", "Jardim das Flores", "Vila Esperança",
    "Santa Maria", "Jardim Paulista", "Vila Verde", "Bairro Alto", "Jardim Primavera", "Vila Rica",
    "Santa Helena", "Jardim Tropical"
]

cidades_estados = [
    ("São Paulo", "SP"), ("Rio de Janeiro", "RJ"), ("Belo Horizonte", "MG"), ("Salvador", "BA"),
    ("Fortaleza", "CE"), ("Curitiba", "PR"), ("Manaus", "AM"), ("Recife", "PE"), ("Porto Alegre", "RS"),
    ("Belém", "PA"), ("Goiânia", "GO"), ("Guarulhos", "SP"), ("Campinas", "SP"), ("São Luís", "MA"),
    ("Maceió", "AL"), ("Natal", "RN"), ("Teresina", "PI"), ("Campo Grande", "MS"), ("João Pessoa", "PB"),
    ("Osasco", "SP"), ("Ribeirão Preto", "SP"), ("Uberlândia", "MG"), ("Sorocaba", "SP"), ("Aracaju", "SE"),
    ("Feira de Santana", "BA"), ("Cuiabá", "MT"), ("Joinville", "SC"), ("Aparecida de Goiânia", "GO"),
    ("Londrina", "PR"), ("Ananindeua", "PA"), ("Porto Velho", "RO"), ("Serra", "ES"), ("Caxias do Sul", "RS"),
    ("Macapá", "AP"), ("Florianópolis", "SC"), ("São Gonçalo", "RJ"), ("Duque de Caxias", "RJ"),
    ("Mogi das Cruzes", "SP"), ("Betim", "MG"), ("Contagem", "MG")
]

def gerar_data_nascimento():
    inicio = date(1950, 1, 1)
    fim = date(2005, 12, 31)
    delta = fim - inicio
    dias_aleatorios = random.randint(0, delta.days)
    return (inicio + timedelta(days=dias_aleatorios)).strftime("%d/%m/%Y")

def gerar_nome():
    if random.random() < 0.5:
        primeiro = random.choice(primeiros_nomes_m)
    else:
        primeiro = random.choice(primeiros_nomes_f)
    sobrenome1 = random.choice(sobrenomes)
    sobrenome2 = random.choice(sobrenomes)
    return f"{primeiro} {sobrenome1} {sobrenome2}"

def gerar_endereco():
    logradouro = random.choice(logradouros)
    nome_rua = random.choice(nomes_ruas)
    numero = random.randint(1, 9999)
    bairro = random.choice(bairros)
    cidade, estado = random.choice(cidades_estados)
    cep = f"{random.randint(10000, 99999)}-{random.randint(100, 999)}"
    return f"{logradouro} {nome_rua}, {numero} - {bairro}, {cidade}/{estado} - CEP {cep}"

# Gerar 12.000 registros
registros = []
for _ in range(12000):
    nome = gerar_nome()
    coordenador = random.choice(coordenadores)
    endereco = gerar_endereco()
    data_nascimento = gerar_data_nascimento()
    registros.append([nome, coordenador, endereco, data_nascimento])

# Salvar CSV
output_path = "/vercel/sandbox/pessoas_ficticias.csv"
with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["NOME", "COORDENADOR", "ENDEREÇO", "DATA DE NASCIMENTO"])
    writer.writerows(registros)

print(f"Arquivo gerado com sucesso: {output_path}")
print(f"Total de registros: {len(registros)}")
