



# EmailGPT
  
Este módulo se conecta ao EmailGPT via chave API  

*Read this in other languages: [English](Manual_EmailGPT.md), [Português](Manual_EmailGPT.pr.md), [Español](Manual_EmailGPT.es.md)*
  
![banner](imgs/Banner_EmailGPT.jpg)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


## Descrição do comando

### Conectar ao EmailGPT
  
Este comando permite que você se conecte ao EmailGPT indicando o servidor e a chave da API.
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|URL do EmailGPT|URL do servidor do EmailGPT|https://emailgpt.rocketbot.com|
|Chave de API do EmailGPT|Chave de API do EmailGPT usada para a conexão.|eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o EmailGPT. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta da conexão. Padrão 300 (5 min). Se excedido, o comando gera um erro.|300|
|Atribuir resultado a variável|Nome da variável onde será atribuído o resultado da execução do comando.|result|

### Obter lista de tarefas
  
Retorna a lista de tarefas ativas ou pausadas da sua conta EmailGPT.
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Atribuir resultado a variável|Nome da variável onde será atribuído o resultado da execução do comando.|result|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o EmailGPT. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|

### Obter resultados de uma tarefa
  
Retorna os resultados de uma tarefa pelo seu ID.
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID da tarefa|ID da tarefa que deseja obter|84cae6f07f7acb7df36b|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o EmailGPT. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Nome da variável onde será atribuído o resultado da execução do comando.|result|
