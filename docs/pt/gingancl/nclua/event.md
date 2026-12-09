---
title: Módulo event
description: Referência completa do módulo event de NCLua (ABNT NBR 15606-2), incluindo classes de eventos ncl, key, user, tcp, http e si e funções de registro, postagem e temporizadores.
---

# Módulo `event`

O modelo de execução de um NCLua é orientado a eventos: um *script* Lua para TV Digital atua como um *tratador de eventos* que responde a interações do controle remoto, sincronismos do documento NCL, temporizadores e comunicações pelo canal de interatividade.

Durante a inicialização, antes de entrar no laço de eventos, o *script* deve registrar pelo menos uma função tratadora com [`event.register`](#eventregister). A partir daí, toda ação executada pela aplicação ocorre em resposta aos eventos recebidos.

```lua
-- código de inicialização
function handler(evt)
  -- código do tratador
end

event.register(handler)
```

Durante sua execução, um NCLua também pode enviar eventos ao ambiente com [`event.post`](#eventpost) (por exemplo, para sinalizar término natural, alterar propriedades ou enviar dados pela rede) ou para si mesmo por meio da classe `user`.

## Classes de Eventos

Um evento é representado por uma tabela Lua na qual o campo `class` é obrigatório e identifica a classe do evento:

```lua
{ class = 'key', type = 'press', key = '0' }
```

### Classe `'ncl'`

Um NCLua comunica-se com o documento NCL em que está inserido exclusivamente por meio desta classe de eventos e dos elos aos quais seu nó de mídia está associado (não interferindo diretamente em outras mídias do documento).

Em elos que acionam o NCLua, o formatador entrega ao tratador registrado um evento descrevendo a ação a ser executada:

```xml
<link xconnector="onBeginStart">
  <bind role="onBegin" component="videoId"/>
  <bind role="start" component="luaId"/>
</link>
```

Quando `videoId` iniciar, o NCLua receberá:

```lua
{ class = 'ncl', type = 'presentation', action = 'start' }
```

De modo inverso, em elos cuja condição depende do NCLua:

```xml
<link xconnector="onEndStart">
  <bind role="onEnd" component="luaId"/>
  <bind role="start" component="imageId"/>
</link>
```

Assim que o NCLua postar o evento abaixo, o elo inicia `imageId`:

```lua
event.post { class = 'ncl', type = 'presentation', action = 'stop' }
```

Os dois tipos principais da classe `ncl` são `'presentation'` e `'attribution'` (eventos de seleção de teclas são entregues pela classe [`'key'`](#classe-key)).

#### Tipo `'presentation'`

Controla a apresentação do nó NCLua ou de uma âncora ([&lt;area&gt;](../handbook/area.md)) específica. Quando o campo `area` (ou `label`) está ausente (`nil`), o evento refere-se ao nó inteiro.

- `class`: `'ncl'`
- `type`: `'presentation'`
- `area` / `label`: `[string]` Nome da âncora associada ao evento (opcional).
- `action`: `[string]` `'start'`, `'stop'`, `'abort'`, `'pause'` ou `'resume'`.

#### Tipo `'attribution'`

Controla propriedades ([&lt;property&gt;](../handbook/property.md)) do nó NCLua seguindo a mesma máquina de estados dos eventos de apresentação. A ação `start` corresponde a `role="set"` em um elo NCL, e `value` é sempre uma `string` (vinda de um atributo XML).

As propriedades do nó NCL não têm vínculo automático com variáveis Lua: para alterar uma propriedade, o script deve postar um evento de atribuição.

```lua
event.post {
  class = 'ncl',
  type = 'attribution',
  property = 'myProp',
  action = 'start',
  value = '10',
}
```

- `class`: `'ncl'`
- `type`: `'attribution'`
- `property` / `name`: `[string]` Nome da propriedade associada ao evento.
- `action`: `[string]` `'start'`, `'stop'`, `'abort'`, `'pause'` ou `'resume'`.
- `value`: `[string]` Novo valor atribuído à propriedade.

### Classe `'key'`

Representa eventos de entrada do controle remoto quando o objeto NCLua possui foco. Como o controle remoto é apenas de entrada, não faz sentido o NCLua postar eventos desta classe para `'out'`.

```lua
{ class = 'key', type = 'press', key = '0' }
```

- `class`: `'key'`
- `type`: `[string]` `'press'` ou `'release'`.
- `key`: `[string]` Código da tecla (por exemplo, `'RED'`, `'GREEN'`, `'YELLOW'`, `'BLUE'`, `'CURSOR_UP'`, `'CURSOR_DOWN'`, `'CURSOR_LEFT'`, `'CURSOR_RIGHT'`, `'ENTER'`, `'BACK'`, `'0'` a `'9'`).

### Classe `'user'`

Permite que aplicações criem eventos internos próprios. Nenhum campo além de `class` é fixado pela norma, e eventos desta classe são postados com destino `'in'`.

```lua
event.post('in', { class = 'user', data = 'mydata' })
```

### Classe `'tcp'`

Fornece comunicação assíncrona via sockets TCP pelo canal de interatividade (canal de retorno).

#### Conexão (`connect`)

```lua
event.post {
  class = 'tcp',
  type = 'connect',
  host = '<addr>',
  port = 80,
  timeout = 5000,
}
```

O resultado é entregue ao tratador de eventos registrado (os campos `connection` e `error` são mutuamente exclusivos):

```lua
evt = {
  class = 'tcp',
  type = 'connect',
  host = '<addr>',
  port = 80,
  connection = '<identifier>',
  error = '<err_msg>',
}
```

#### Envio e Recebimento de Dados (`data`)

Envio de dados pelo canal de retorno:

```lua
event.post {
  class = 'tcp',
  type = 'data',
  connection = '<identifier>',
  value = '<string>',
  timeout = 5000,
}
```

Recebimento de dados (novamente, `connection` e `error` são mutuamente exclusivos):

```lua
evt = {
  class = 'tcp',
  type = 'data',
  value = '<string>',
  connection = '<identifier>',
  error = '<err_msg>',
}
```

#### Desconexão (`disconnect`)

```lua
event.post {
  class = 'tcp',
  type = 'disconnect',
  connection = '<identifier>',
}
```

### Classes Adicionais (`'http'` e `'si'`)

Em versões mais recentes da norma (ABNT NBR 15606-2 / NCL 3.1+), o módulo `event` também contempla:

- **`'http'`**: Requisições e respostas HTTP/HTTPS assíncronas (`type = 'response'`, `method`, `url`, `headers`, `body`, `code`, `error`).
- **`'si'`**: Notificações de tabelas de Informações de Serviço (SI/PSI) do fluxo de radiodifusão (`type`, `section`, `pid`, `data`), quando suportado pelo receptor.

## Funções

| Função | Assinatura | Descrição |
| :--- | :--- | :--- |
| [`event.register`](#eventregister) | `event.register([pos,] f [, class, ...])` | Registra a função `f` como tratadora de eventos, opcionalmente na posição `pos` e com filtro por classe. |
| [`event.unregister`](#eventunregister) | `event.unregister(f)` | Remove `f` da lista de funções tratadoras de eventos. |
| [`event.post`](#eventpost) | `event.post([dst,] evt)` | Posta a tabela de evento `evt` para `'out'` (formatador NCL, padrão) ou `'in'` (fila interna). |
| [`event.timer`](#eventtimer) | `event.timer(time, f)` | Agenda a execução de `f` após `time` milissegundos e retorna uma função de cancelamento. |
| [`event.uptime`](#eventuptime) | `event.uptime()` | Retorna o tempo decorrido em milissegundos desde o início da aplicação. |

### `event.register`

```lua
event.register([pos,] f [, class, ...])
```

Registra `f` como tratadora de eventos.

- `pos` (`[number]`, opcional): Posição de inserção na lista de tratadores. Quando omitido, a função é inserida no final.
- `f` (`[function]`): Função com assinatura `function f(evt)` que pode retornar `true` para indicar que o evento foi consumido e não deve ser repassado aos demais tratadores.
- `class, ...` (opcional): Filtros de classe e campos específicos (por exemplo, `event.register(onKey, 'key')`).

O formatador garante que os tratadores recebem os eventos na ordem de registro enquanto nenhum deles retornar `true`. Cada tratador deve retornar rapidamente, pois nenhum outro evento é processado enquanto ele estiver em execução.

### `event.unregister`

```lua
event.unregister(f)
```

Remove a função `f` da lista de tratadores; novos eventos não serão mais enviados a ela.

- `f` (`[function]`): Função de tratamento registrada anteriormente.

### `event.post`

```lua
sent, err_msg = event.post([dst,] evt)
```

Posta o evento `evt`.

- `dst` (`[string]`, opcional): Destinatário do evento: `'in'` (própria aplicação) ou `'out'` (formatador NCL, valor padrão quando omitido).
- `evt` (`[table]`): Tabela descrevendo o evento.

Retorna:

- `sent` (`[boolean]`): Indica se o evento foi enviado com sucesso.
- `err_msg` (`[string]`): Mensagem de erro em caso de falha.

### `event.timer`

```lua
unreg = event.timer(time, f)
```

Cria um temporizador que expira após `time` milissegundos e chama `f()`.

- `time` (`[number]`): Tempo em milissegundos. O valor `0` é válido e agenda `f` para executar assim que possível (nunca de forma síncrona dentro de um tratador).
- `f` (`[function]`): Função de retomada sem parâmetros (`function() end`), que também deve retornar rapidamente.

Retorna:

- `unreg` (`[function]`): Função que, quando chamada, cancela o temporizador.

### `event.uptime`

```lua
ms = event.uptime()
```

Retorna o número de milissegundos decorridos desde o início da execução do NCLua.
