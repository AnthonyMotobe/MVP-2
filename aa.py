import csv
import os

# --- Detectar pasta Downloads ---
home = os.path.expanduser("~")  # pega a pasta do usuário
downloads_path = os.path.join(home, "Downloads")
csv_file = os.path.join(downloads_path, "leads_detectados.csv")

# --- Lista simulando posts ---
posts = [
    {"empresa": "LogiMax", "conteudo": "Precisamos melhorar logística"},
    {"empresa": "TechMan", "conteudo": "Buscando parceiros de manutenção"},
    {"empresa": "FoodPlus", "conteudo": "Nova linha de produtos em desenvolvimento"},
    {"empresa": "BuildIt", "conteudo": "Procurando fornecedores de obras"},
    {"empresa": "HealthCorp", "conteudo": "Treinamento interno concluído"}
]

# --- Palavras-chave que indicam intenção de terceirização ---
keywords = ["buscando parceiros", "precisamos melhorar", "procurando fornecedores", "contratar serviços"]

# --- Detectar leads ---
leads = []
for post in posts:
    for kw in keywords:
        if kw.lower() in post["conteudo"].lower():
            leads.append(post)
            break

# --- Mostrar leads no console ---
print("\nLeads detectados:")
for lead in leads:
    print(f"- {lead['empresa']}: {lead['conteudo']}")

# --- Salvar leads em CSV na pasta Downloads ---
with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["empresa", "conteudo"])
    writer.writeheader()
    for lead in leads:
        writer.writerow(lead)

print(f"\n{len(leads)} leads capturados e salvos em '{csv_file}'")
