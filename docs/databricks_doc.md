# 📊 Databricks Setup & PySpark Validation

## 🧾 Overview

Este documento descreve o processo de configuração do ambiente Databricks Community Edition e a validação de execução de código PySpark utilizando DataFrames.

O objetivo foi garantir que o ambiente está corretamente configurado para processamento distribuído de dados com Apache Spark.

---

## ⚙️ Environment Setup

### ✔️ Plataforma utilizada

* Databricks Community Edition

### ✔️ Etapas realizadas

* Criação da conta no Databricks
* Verificação de e-mail
* Acesso ao workspace
* Criação de cluster

### ✔️ Configuração do Cluster

* Runtime: Databricks Runtime padrão (Spark)
* Status: **Running (ativo)**

---

## 🧪 Notebook de Teste

Um notebook foi criado no workspace para validação do ambiente com PySpark.

---

## 📦 DataFrame 1 — Criação Simples e Filtro

### Código executado:

```python
data = [
    ("Alice", 25),
    ("Bob", 30),
    ("Charlie", 35)
]

df = spark.createDataFrame(data, ["name", "age"])

df.show()

filtered_df = df.filter(df.age > 26)
filtered_df.show()
```

### ✔️ Resultado

* DataFrame criado com sucesso
* Filtro aplicado corretamente
* Dados exibidos no notebook

---

## 📦 DataFrame 2 — Uso de Schema e Transformações

### Código executado:

```python
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

data = [
    ("Alice", 25, "A"),
    ("Bob", 30, "B"),
    ("Charlie", 35, "A")
]

schema = StructType([
    StructField("name", StringType(), True),
    StructField("age", IntegerType(), True),
    StructField("category", StringType(), True)
])

df2 = spark.createDataFrame(data, schema)

filtered_df2 = df2.filter(df2.age > 25)
selected_df2 = df2.select("name")
grouped_df2 = df2.groupBy("category").count()

filtered_df2.show()
selected_df2.show()
grouped_df2.show()
```

### ✔️ Resultado

* DataFrame criado com schema explícito
* Transformações executadas:

  * Filtro
  * Seleção de coluna
  * Agrupamento com contagem
* Execução confirmada via actions (`show()`)

---

## 🧠 Conceitos Validados

Durante os testes, foram validados conceitos fundamentais do Spark:

* **Criação de DataFrames**
* **Schema explícito vs inferido**
* **Transformações (lazy execution)**
* **Actions (trigger de execução)**
* **Operações básicas de dados (filter, select, groupBy)**

---

## 🔐 Segurança

* Credenciais da conta armazenadas de forma segura
* Nenhuma informação sensível exposta no notebook

---

## 📸 Evidência

📌 Screenshot anexado demonstrando:

* Cluster em execução (Running)
* Notebook executando comandos PySpark
* Output de DataFrame exibido corretamente

---

## ✅ Conclusão

O ambiente Databricks foi configurado com sucesso e está funcional para execução de workloads em PySpark.
As operações realizadas confirmam que o cluster está ativo e apto para processamento distribuído de dados.

---

## 🚀 Próximos Passos

* Persistência de dados (write/read)
* Integração com fontes externas
* Pipeline de dados completo (ETL)
* Otimizações de performance em Spark
