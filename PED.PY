from fpdf import FPDF

# Criando o conteúdo do PDF
sprint1_title = "SPRINT 1 - Concluído"
sprint1_period = "Período: 27/09/2025 até 11/10/2025"
sprint1_done = [
    "1. Backend - Módulo de Imóveis",
    "2. Backend - Autenticação de Usuário",
    "3. Estruturação inicial do Backend e Frontend",
    "4. Ajustes no gerenciamento de usuários",
    "5. Definição e implementação de regras de negócio",
    "6. Proteção de rotas com autenticação",
    "7. Criação e implementação do banco de dados",
    "8. Backend - Módulo de Inquilinos",
    "9. Frontend - Imóveis (95% concluído) - Integração com API-CEP concluída",
    "10. Frontend - Inquilinos (50% concluído)",
    "11. Frontend - Autenticação de Usuário",
    "12. Estruturação da Landing Page",
    "13. Teste de Chatbot (fora do escopo do MVP - postergado)",
    "14. Estruturação de proteção de rotas com base em roles de usuário"
]
sprint1_pending = [
    "Finalizar CRUD de Imóveis (Frontend)",
    "Finalizar CRUD de Inquilinos (Frontend)"
]

sprint2_title = "SPRINT 2 - Planejada"
sprint2_period = "Período: 13/10/2025 até 25/10/2025"
sprint2_pending = [
    "Finalização do Frontend - CRUD de Imóveis",
    "Finalização do Frontend - CRUD de Inquilinos"
]
sprint2_new_tasks = [
    "1. CRUD de Contratos (Backend e Frontend) - Responsável: Igor",
    "2. CRUD de Usuários (Backend e Frontend) - Responsável: Hugo",
    "3. Proteção de Rotas (Backend e Frontend) - Responsável: Hugo",
    "4. Deploy em Ambiente de Homologação (VPS) - Responsável: Igor",
    "5. Painel Kanban de Tarefas - Responsável: Albert",
    "6. Middleware de Validação de Plano - Responsável: Albert",
    "7. Criação de Permissões de Acesso - Responsável: Hugo",
    "8. Gestão Completa de Locações - Responsável: Igor",
    "9. Geração de Relatórios Imobiliários - Responsáveis: Igor / Hugo",
    "10. Dashboard Executivo - Responsável: Igor"
]

# Criando o PDF
pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, sprint1_title, ln=True)
pdf.set_font("Arial", '', 12)
pdf.cell(0, 10, sprint1_period, ln=True)

pdf.ln(5)
pdf.set_font("Arial", 'B', 12)
pdf.cell(0, 8, "Concluído:", ln=True)
pdf.set_font("Arial", '', 11)
for item in sprint1_done:
    pdf.multi_cell(0, 7, f"- {item}")

pdf.ln(3)
pdf.set_font("Arial", 'B', 12)
pdf.cell(0, 8, "Pendente:", ln=True)
pdf.set_font("Arial", '', 11)
for item in sprint1_pending:
    pdf.multi_cell(0, 7, f"- {item}")

# Segunda página para a Sprint 2
pdf.add_page()
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, sprint2_title, ln=True)
pdf.set_font("Arial", '', 12)
pdf.cell(0, 10, sprint2_period, ln=True)
pdf.ln(5)

pdf.set_font("Arial", 'B', 12)
pdf.cell(0, 8, "Tarefas planejadas:", ln=True)
pdf.set_font("Arial", '', 11)
for item in sprint2_pending:
    pdf.multi_cell(0, 7, f"- {item}")

pdf.ln(3)
pdf.set_font("Arial", 'B', 12)
pdf.cell(0, 8, "Novas tarefas:", ln=True)
pdf.set_font("Arial", '', 11)
for item in sprint2_new_tasks:
    pdf.multi_cell(0, 7, item)

# Salvar o PDF no diretório do projeto
output_path = r"c:\Users\IgorCabral\Desktop\task-manager-master\PED.pdf"
pdf.output(output_path)
print(f"PDF gerado: {output_path}")
