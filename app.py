import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define o caminho absoluto para o diretório do app
basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__,
            static_folder=os.path.join(basedir, 'static'),
            template_folder=os.path.join(basedir, 'templates'))

@app.route("/")
def index():
    return render_template("index.html")

# Rota corrigida para corresponder ao frontend
@app.route("/generate_lesson_plan", methods=["POST"])
def gerar():
    data = request.get_json()

    # Dados do formulário
    lesson_title = data.get("lessonTitle")
    lesson_description = data.get("lessonDescription")
    learning_objectives = data.get("learningObjectives")
    subject = data.get("subject")
    grade_level = data.get("gradeLevel")
    student_count = data.get("studentCount")
    average_age = data.get("averageAge")
    duration = data.get("duration")
    resources = data.get("resources")
    has_neurodivergent = data.get("hasNeurodivergent")

    # Prompt base
    prompt = f"""
Você é uma Inteligência Artificial especialista em educação inclusiva e neurodivergente, com foco em gerar conteúdos de alta qualidade para docentes.  
Use as informações abaixo para gerar um plano de aula completo e inclusivo.

INFORMAÇÕES DA AULA:
- Título da Aula: {lesson_title}
- Descrição da Aula: {lesson_description}
- Objetivos de Aprendizagem: {learning_objectives}
- Disciplina: {subject}
- Nível de Ensino: {grade_level}
- Número de Alunos: {student_count}
- Idade Média da Turma: {average_age}
- Duração da Aula (minutos): {duration}
- Recursos Disponíveis: {resources}
- Incluir estratégias para alunos com neurodivergências: {'Sim' if has_neurodivergent else 'Não'}

Por favor, gere um plano de aula detalhado, incluindo:
1. Título da Aula
2. Objetivos de Aprendizagem
3. Conteúdo Programático (tópicos)
4. Metodologias e Estratégias Didáticas (com foco em inclusão se aplicável)
5. Recursos Necessários
6. Avaliação
7. Bibliografia Sugerida (se aplicável)

Formate a saída em Markdown, com títulos e subtítulos claros.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o", # Usando o modelo gpt-4o-mini que está disponível
            messages=[
                {"role": "system", "content": "Você é uma IA educacional inclusiva especializada em gerar materiais para docentes."},
                {"role": "user", "content": prompt}
            ]
        )

        lesson_plan_content = response.choices[0].message.content
        return jsonify({
            "title": lesson_title,
            "description": lesson_description,
            "lesson_plan": lesson_plan_content
        })
    except Exception as e:
        print(f"Erro ao chamar a API da OpenAI: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
