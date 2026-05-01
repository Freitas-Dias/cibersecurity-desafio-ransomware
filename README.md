# 🔐 Simulador de Criptografia + Recuperação de Arquivos

> **Projeto educacional** desenvolvido como parte do Desafio de Cybersecurity da [DIO (Digital Innovation One)](https://www.dio.me/).
> Simula o comportamento técnico de um ransomware para fins de aprendizado em segurança da informação.

---

## ⚠️ Aviso Legal / Disclaimer

Este projeto foi criado **exclusivamente para fins educacionais**. Todo o código aqui presente demonstra conceitos de criptografia simétrica em um ambiente controlado.

> **É ilegal, antiético e criminoso** utilizar técnicas de ransomware em sistemas reais sem a autorização explícita do proprietário. O autor deste projeto não se responsabiliza pelo uso indevido do código.

---

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Conceitos Técnicos](#conceitos-técnicos)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Como Executar](#como-executar)
- [Fluxo de Funcionamento](#fluxo-de-funcionamento)
- [Decisões de Design](#decisões-de-design)
- [Segurança e Boas Práticas](#segurança-e-boas-práticas)

---

## 📖 Sobre o Projeto

Um **ransomware** é um tipo de malware que criptografa os arquivos da vítima e exige um resgate (em geral, em criptomoedas) para devolver o acesso. Compreender seu funcionamento técnico é fundamental para profissionais de segurança da informação.

Este simulador recria as **duas fases centrais** de um ransomware:

| Fase | Script | Descrição |
|------|--------|-----------|
| 🔒 Criptografia | `encrypter.py` | Varre um diretório, criptografa arquivos elegíveis e salva a chave |
| 🔓 Recuperação  | `decrypter.py` | Localiza arquivos criptografados e os restaura usando a chave correta |

---

## 🧠 Conceitos Técnicos

### Criptografia Simétrica

A criptografia **simétrica** utiliza a **mesma chave** tanto para cifrar quanto para decifrar os dados. É muito mais rápida que a assimétrica, o que a torna adequada para criptografar grandes volumes de arquivos.

```
Dado Original  ──[Chave]──►  Dado Criptografado
Dado Criptografado  ──[Mesma Chave]──►  Dado Original
```

### Algoritmo Fernet

O módulo [Fernet](https://cryptography.io/en/latest/fernet/) da biblioteca `cryptography` implementa:

- **AES-128 no modo CBC** (Advanced Encryption Standard) para cifrar os dados
- **HMAC com SHA-256** para garantir a integridade (autenticidade) do conteúdo
- **IV (Initialization Vector)** aleatório a cada operação, garantindo que o mesmo dado produza resultados diferentes a cada cifragem

### Por que Fernet e não AES puro?

O Fernet é uma abstração segura de alto nível: ele gerencia automaticamente IV, padding e autenticação. Implementar AES diretamente exigiria cuidado manual com esses detalhes, o que é uma fonte comum de vulnerabilidades na criptografia artesanal.

### O papel da chave

A chave é gerada pelo `encrypter.py` e salva no arquivo `ransomware.key`. Sem ela, a descriptografia é matematicamente inviável com a tecnologia atual. Em um ransomware real, essa chave seria enviada ao servidor do atacante — o que ilustra o vetor de extorsão.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Versão | Finalidade |
|------------|--------|------------|
| Python | 3.8+ | Linguagem principal |
| cryptography | ≥ 41.0 | Algoritmo Fernet (AES-128 + HMAC-SHA256) |
| pathlib | stdlib | Navegação e manipulação de caminhos de arquivo |
| os | stdlib | Remoção de arquivos originais após processamento |

---

## 📁 Estrutura do Projeto

```
cibersecurity-desafio-ransomware/
│
├── encrypter.py        # Lógica de criptografia
├── decrypter.py        # Lógica de descriptografia/recuperação
├── README.md           # Este arquivo
│
├── images/             # (opcional) Capturas de tela do projeto em execução
│   ├── encrypt_demo.png
│   └── decrypt_demo.png
│
└── teste.txt           # Arquivo de exemplo para demonstração
```

---

## 🚀 Como Executar

### Pré-requisitos

```bash
# Python 3.8 ou superior
python --version

# Instalar a dependência necessária
pip install cryptography
```

### 1️⃣ Criptografar arquivos

```bash
# Criptografa arquivos no diretório atual
python encrypter.py

# Ou especifique um diretório alvo
python encrypter.py /caminho/para/pasta_de_teste
```

**Saída esperada:**

```
=======================================================
  SIMULADOR DE RANSOMWARE — Fins Educacionais
  DIO | Desafio Cybersecurity
=======================================================

[+] Chave criptográfica gerada e salva em: ransomware.key
    ⚠  GUARDE essa chave! Sem ela a descriptografia é impossível.

[*] Diretório alvo : /home/usuario/pasta_de_teste
[*] Extensões alvo : .txt, .pdf, .docx, .xlsx, .csv, .json

  [✓] Criptografado: relatorio.txt  →  relatorio.txt.encrypted
  [✓] Criptografado: dados.csv      →  dados.csv.encrypted

=======================================================
  Arquivos encontrados  : 2
  Arquivos criptografados: 2
=======================================================

  🔒 Seus arquivos foram criptografados.
  Para recuperá-los, execute o decrypter.py com a
  chave salva em 'ransomware.key'.
```

### 2️⃣ Descriptografar/Recuperar arquivos

```bash
# Descriptografa usando a chave padrão (ransomware.key no diretório atual)
python decrypter.py

# Ou especifique diretório e arquivo de chave
python decrypter.py /caminho/para/pasta_de_teste ransomware.key
```

**Saída esperada:**

```
=======================================================
  SIMULADOR DE RECUPERAÇÃO — Fins Educacionais
  DIO | Desafio Cybersecurity
=======================================================

[+] Chave carregada de: ransomware.key

[*] Diretório alvo : /home/usuario/pasta_de_teste
[*] Sufixo buscado : *.encrypted

  [✓] Restaurado: relatorio.txt.encrypted  →  relatorio.txt
  [✓] Restaurado: dados.csv.encrypted      →  dados.csv

=======================================================
  Arquivos encontrados   : 2
  Arquivos restaurados   : 2
=======================================================

  🔓 Arquivos restaurados com sucesso!
```

---

## 🔄 Fluxo de Funcionamento

```
┌─────────────────────────────────────────────────────────┐
│                     encrypter.py                        │
│                                                         │
│  1. Gera chave Fernet aleatória (256 bits)              │
│  2. Salva chave em 'ransomware.key'                     │
│  3. Varre diretório alvo recursivamente                 │
│  4. Para cada arquivo elegível:                         │
│     a. Lê conteúdo em bytes                             │
│     b. Cifra com Fernet (AES-128 + HMAC)                │
│     c. Salva como 'arquivo.ext.encrypted'               │
│     d. Remove arquivo original                          │
└─────────────────────────────────────────────────────────┘
                          │
                    (chave salva)
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│                     decrypter.py                        │
│                                                         │
│  1. Carrega chave de 'ransomware.key'                   │
│  2. Varre diretório buscando '*.encrypted'              │
│  3. Para cada arquivo encontrado:                       │
│     a. Lê conteúdo criptografado                        │
│     b. Valida integridade (HMAC) e decifra              │
│     c. Restaura arquivo com nome original               │
│     d. Remove arquivo '.encrypted'                      │
└─────────────────────────────────────────────────────────┘
```

---

## 🧩 Decisões de Design

### Por que criptografia simétrica e não assimétrica?

Ransomwares reais frequentemente usam um esquema **híbrido**: criptografia assimétrica (RSA) para proteger a chave simétrica, e criptografia simétrica (AES) para cifrar os arquivos. Neste simulador educacional, utilizamos apenas a camada simétrica (Fernet) para manter a implementação didática e focada no conceito central.

### Por que remover o arquivo original?

Em um ransomware real, o arquivo original é substituído para forçar a dependência da chave. Aqui, essa lógica é replicada para demonstrar o comportamento, mas **em um ambiente de teste isolado**.

### Tratamento de erros

Ambos os scripts tratam individualmente os erros por arquivo (`InvalidToken`, `PermissionError`, exceções genéricas), garantindo que uma falha em um único arquivo não interrompa o processo inteiro — comportamento que reflete implementações reais.

---

## 🛡️ Segurança e Boas Práticas

Este projeto serve também como um estudo do que **não fazer** em segurança:

| Vulnerabilidade Simulada | Contramedida Real |
|--------------------------|-------------------|
| Chave salva localmente | Em ataques reais, a chave é exfiltrada para servidor C2 |
| Sem ofuscação de código | Malwares reais utilizam técnicas de ofuscação e packing |
| Sem persistência | Ransomwares reais persistem via registro ou cron jobs |
| Escopo limitado de arquivos | Ataques reais varrem toda a máquina e compartilhamentos de rede |

**Defesas recomendadas contra ransomware:**
- ✅ Backups regulares em mídias desconectadas (regra 3-2-1)
- ✅ Atualização constante de sistemas operacionais e softwares
- ✅ Uso de EDR (Endpoint Detection and Response)
- ✅ Princípio do menor privilégio para usuários e processos
- ✅ Segmentação de rede para limitar movimentação lateral

---

## 👤 Autor

**Ricardo**
Pesquisador | Estudante de Ciência de Dados | Universidade de Pernambuco

Projeto desenvolvido como parte do bootcamp de Cybersecurity da **DIO — Digital Innovation One**.

---

## 📜 Licença

Este projeto é disponibilizado para fins educacionais.
Uso indevido é de total responsabilidade do usuário.
