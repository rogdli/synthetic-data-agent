# 🤖 Synthetic Data Agent with LangGraph

> Asistente inteligente que genera datasets csv sintéticos a partir de lenguaje natural, orquestado con grafos de agentes.

![Demo del Proyecto](/image.png) 

## 📋 Descripción

Este proyecto soluciona la necesidad de obtener datos de prueba realistas ("Dummy Data") de forma rápida. A diferencia de los generadores aleatorios simples, este sistema utiliza un **LLM (Llama 3 vía Groq)** para entender el contexto semántico y un **Motor Determinístico (Faker)** para generar los datos masivamente, garantizando consistencia lógica y privacidad.

La arquitectura está desacoplada utilizando **LangGraph**, permitiendo un flujo escalable y mantenible.

## 🚀 Tech Stack

* **Orquestación:** [LangGraph](https://langchain-ai.github.io/langgraph/) (Stateful Agents)
* **LLM Engine:** Groq API (Modelo Llama-3.3-70b)
* **Frontend:** Streamlit
* **Generación de Datos:** Python Faker + Pandas + NumPy

## ⚙️ Instalación y Uso

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/TU_USUARIO/synthetic-data-agent.git](https://github.com/TU_USUARIO/synthetic-data-agent.git)
    cd synthetic-data-agent
    ```

2.  **Crear entorno virtual e instalar dependencias:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Configurar Variables de Entorno:**
    * Renombrá el archivo `.env.example` a `.env`.
    * Agregá una API Key de Groq (Gratis en [console.groq.com](https://console.groq.com)).

4.  **Ejecutar la aplicación:**
    ```bash
    streamlit run app.py
    ```

## 🧠 Arquitectura del Agente

El sistema utiliza un grafo de estados (`StateGraph`) con el siguiente flujo:

1.  **User Input:** El usuario define su necesidad
2.  **Schema Designer Node (LLM):** Traduce el texto a un esquema JSON estricto con *constraints*
3.  **Data Generator Node (Python):** Interpreta el JSON, aplica reglas de coherencia (ej: si es "mujer", usa nombres femeninos) y genera el DataFrame
4.  **Output:** Renderizado y descarga en CSV

## 💡 Tips para Prompts Efectivos

El agente funciona mejor siendo explícito con las reglas de negocio. Indicaciones sobre cómo pedir datos:

1.  **Definir Listas de Opciones:**
    * En lugar de: *"Genera una categoría de producto"*
    * Mejor: *"Categoría (Electrónica, Hogar o Juguetes)"* -> *Esto garantiza que solo salgan esos valores.*

2.  **Establecer Límites Numéricos:**
    * En lugar de: *"Salarios realistas"*
    * Mejor: *"Salario anual entre 25000 y 80000"* -> *El sistema forzará estos rangos matemáticamente.*

3.  **Fechas Inteligentes:**
    * Usa la palabra **"Nacimiento"** si pedís edad (el sistema sincronizará ambas).
    * Usa **"Fecha de Alta/Registro"** para obtener fechas recientes (últimos 5 años).

4.  **Contexto Semántico:**
    * Si pedíss **"Mujeres"** u **"Hombres"**, el sistema ajustará los nombres automáticamente.