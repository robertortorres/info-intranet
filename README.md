# 🏥 Portal Informações – Medsel
Intranet da clínica médica com painel administrativo estilo WordPress.

## Estrutura
```
intranet/
├── docker-compose.yml   ← orquestra app + banco
├── Dockerfile
├── requirements.txt
├── app/
│   ├── main.py          ← FastAPI + todas as rotas
│   ├── models.py        ← banco de dados (PostgreSQL)
│   ├── auth.py          ← login / JWT
│   └── seed.py          ← dados iniciais (convênios, seções...)
└── templates/
    ├── portal/          ← telas públicas (sem login)
    └── admin/           ← painel administrativo
```

## ▶ Como rodar

### 1. Instale o Docker
- Windows/Mac: https://www.docker.com/products/docker-desktop
- Linux: `sudo apt install docker.io docker-compose`

### 2. Suba o sistema
```bash
# Na pasta do projeto:
docker compose up -d
```
Aguarde ~30 segundos na primeira vez (instala dependências e cria banco).

### 3. Acesse
| URL | O que é |
|-----|---------|
| `http://localhost` | Portal para atendentes (sem login) |
| `http://localhost/admin` | Painel administrativo |

Na rede da clínica, substitua `localhost` pelo IP do servidor:
- Ex: `http://192.168.1.100` e `http://192.168.1.100/admin`

---

## 🔐 Credenciais iniciais

| Usuário | Senha | Perfil |
|---------|-------|--------|
| `admin` | `medsel2024` | Administrador total |
| `atendente` | `atende123` | Só visualiza |

**⚠ Troque as senhas assim que subir o sistema!**

---

## 📖 Perfis de Acesso

| Perfil | O que pode fazer |
|--------|-----------------|
| **admin** | Tudo: seções, itens, usuários |
| **editor** | Criar/editar/excluir seções e itens |
| **viewer** | Só ver o portal (sem /admin) |

---

## 🔧 Comandos úteis

```bash
# Ver logs
docker compose logs -f app

# Reiniciar
docker compose restart app

# Parar tudo
docker compose down

# Parar e apagar banco (CUIDADO)
docker compose down -v

# Atualizar após mudanças no código
docker compose up -d --build
```

---

## ⚙ Configuração de Porta

Por padrão sobe na porta 80. Para mudar para outra porta, edite `docker-compose.yml`:
```yaml
ports:
  - "8080:8000"   # muda 80 para 8080
```

---

## 🌐 IP estático na rede

Para acessar pelo IP da máquina na rede:
1. Descubra o IP: `ip addr` (Linux) ou `ipconfig` (Windows)
2. Configure no roteador um IP fixo para essa máquina
3. Acesse: `http://192.168.X.X` de qualquer computador da rede
