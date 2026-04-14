# Cosmology Calculator API BaaS

Um motor abstrato de cálculos cosmológicos que fornece dados sobre distâncias, volumes e idades do universo usando o poder matemático da biblioteca `astropy`. 

O projeto conta com uma API segura construída em FastAPI e uma interface web inspirada no design clássico do Windows XP

![Interface do Cosmology Calculator](app/static/image.png)

## Funcionalidades
- Injeção de Dependências: O backend escolhe automaticamente se usa o modelo FlatLambdaCDM (Universo plano) ou LambdaCDM com base na soma dos parâmetros de densidade $\Omega_m$ e $\Omega_\Lambda$.

- Cálculos Precisos: Retorna Idade do Universo (Gyr), Distância de Luminosidade (Mpc) e Volume Comóvel (Gpc³) baseados no redshift (z)
- Segurança (Rate Limiting): A API possui proteção via slowapi limitando 5 requisições por minuto por IP para evitar ataques de força bruta ou estouro de CPU com redshifts massivos.
- Frontend: HTML/CSS/JS puro modelada com janela clássica, fontes e caixas texturizadas do antigo Windows XP (Luna theme).

## Stack de Tecnologias Usadas
* Backend: Python 3, FastAPI, Uvicorn, Pydantic (Validação/Schemas)
* Astrophysics Engine: Astropy, SciPy (integral hypergeométrica)
* Segurança: SlowAPI
* Frontend: HTML, CSS e JavaScript

## Como Rodar o Projeto

1. Certifique-se de estar com seu ambiente virtual ativado ou python instalado.
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Inicie o servidor ASGI:
   ```bash
   uvicorn app.main:app --reload
   ```
4. Acesse pelo navegador em: [http://127.0.0.1:8000](http://127.0.0.1:8000)

