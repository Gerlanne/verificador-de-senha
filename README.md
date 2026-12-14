# 🔐 Verificador de Senha

Programa em **Python** que analisa uma senha digitada pelo usuário e diz se ela é **fraca ou forte**.

Projeto criado durante meus estudos em **Análise e Desenvolvimento de Sistemas** e **Cibersegurança**, para praticar lógica de programação e entender o que torna uma senha segura.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-concluído-brightgreen?style=for-the-badge)

---

## 📌 Sobre o projeto

Senhas fracas ainda são uma das principais portas de entrada para ataques como **força bruta** e **ataques de dicionário**. Este verificador ajuda o usuário a saber se a senha dele segue regras básicas de segurança.

## ✅ O que o programa verifica

Para ser considerada **forte**, a senha precisa ter:

- Pelo menos **8 caracteres**
- Pelo menos uma letra **maiúscula**
- Pelo menos uma letra **minúscula**

| Resultado | Significado |
|-----------|-------------|
| 🔴 Senha fraca | Deixa de atender algum critério |
| 🟢 Senha forte | Atende todos os critérios |

## 🛠️ Tecnologias

- Python 3
- Estruturas de repetição (`for`) e condicionais (`if`)
- Métodos de string: `isupper()`, `islower()`, `len()`

## ▶️ Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/Gerlanne/verificador-de-senha.git
   ```
2. Entre na pasta:
   ```bash
   cd verificador-de-senha
   ```
3. Execute o programa:
   ```bash
   python senha.py
   ```

## 💻 Exemplo de uso

```
digite a senha abc123
senha fraca
```

```
digite a senha MinhaSenha2026
senha forte
```

## 📚 O que aprendi

- Receber dados do usuário com `input()`
- Percorrer cada caractere de uma string com `for`
- Usar variáveis booleanas (`True` / `False`) como "marcadores"
- Combinar condições com `and`

## 🚀 Melhorias futuras

- [ ] Exigir números
- [ ] Exigir caracteres especiais (`! @ # $ % & *`)
- [ ] Mostrar ao usuário o que falta para a senha ficar forte
- [ ] Criar um gerador de senhas fortes

## 👩‍💻 Autora

**Gerlane Moniquy**
Estudante de Análise e Desenvolvimento de Sistemas | Cibersegurança

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/gerlanne-moniquy-0b26793b0)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Gerlanne)
