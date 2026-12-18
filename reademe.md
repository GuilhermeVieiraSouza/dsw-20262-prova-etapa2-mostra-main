# Questões

## Q1 e)
Os validators mudam regras dentro do banco de dados, as "constraints" que poderia ser aplicadas via SQL, por isso ao criar um validator e aplica-lo ele gera migrations.
o admin usa o modelform, dessa forma a maneira como ele funciona e os campos que ele mostra dependem do model, se ele mudar o admin se atualiza tambem.

## Q2 e)
O csrf_token evita que outros sites possam enviar formularios se passando pelo site verdadeiro para o backend, caso o banckend receba formulario sem o csrf_token valido ela sabera que esse não faz parte de seu site e irá bloquea-lo. dessa forma, se removermos o csrf_token do formulario o django não conseguira distinguir se realmente é um formulario valido e vai bloquea-lo, dando um aviso de erro.

## Q4 f) 
pois o metodo POST serve para alterar dados, o metodo get não deve alterar dados nem fazer ações potencialmente perigosas dentro do sistema, caso fosse aceito o delete atraves do metodo get poderiam ser provocados deleções acidentais. se por exemplo a pessoa clicasse sem querer em deletar e diretamente houvesse a deleção(só por acessar /id/excluir/) o usuario poderia deletar sem querer  algum projeto importante, o que não seria o ideal.