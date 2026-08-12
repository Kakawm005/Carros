from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_car_ai_bio(model, brand, year):
    prompt = '''
    Me mostre uma descrição de venda para o carro {} {} {} em apenas 250 caracteres. Fale coisas específicas desse modelo.
    '''
    prompt = prompt.format(brand, model, year)
    client = OpenAI()
    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ],
        max_completion_tokens=1000,
    )
    return response.choices[0].message.content