# 🛡️ Gerador de CPF em Python

Este é um utilitário simples em Python projetado para gerar números de CPF (Cadastro de Pessoas Físicas) que respeitam o algoritmo oficial de validação de dígitos verificadores.

O projeto é modular, separando a lógica de geração randômica, o cálculo matemático dos dígitos e a formatação visual do documento.

---

## 🚀 Funcionalidades

* **Geração Aleatória:** Cria os 9 primeiros dígitos de forma randômica.
* **Cálculo de Dígitos:** Aplica a regra de cálculo do primeiro e segundo dígito verificador.
* **Formatação Automática:** Exibe o resultado no padrão `000.000.000-00`.

## 📂 Estrutura do Projeto

O código está dividido em três módulos para facilitar a manutenção e organização:

| Arquivo | Função |
| :--- | :--- |
| `main.py` | Ponto de entrada do programa. Orquestra a geração e exibe o resultado final. |
| `generator.py` | Contém o núcleo da lógica (geração aleatória e cálculo dos dígitos). |
| `formatter.py` | Responsável por aplicar a máscara de pontuação (pontos e traço). |

## 🛠️ Como Executar

1.  **Pré-requisitos:** Certifique-se de ter o **Python 3.x** instalado.
2.  **Arquivos:** Garanta que os três arquivos (`main.py`, `generator.py` e `formatter.py`) estejam na mesma pasta.
3.  **Execução:** No terminal ou prompt de comando, execute:

```bash
python main.py